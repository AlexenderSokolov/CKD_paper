"""Verify this handoff's manifest, frozen index, and NPZ archive integrity."""
from pathlib import Path
import csv
import hashlib
import json
import sys
import zipfile


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / "SOURCE_MANIFEST.json").read_text(encoding="utf8"))
    errors = []
    for entry in manifest["files"]:
        p = (root / entry["path"]).resolve()
        if not p.is_relative_to(root):
            errors.append(f"Unsafe manifest path: {entry['path']}")
        elif not p.is_file():
            errors.append(f"Missing file: {entry['path']}")
        elif p.stat().st_size != entry["bytes"] or digest(p) != entry["sha256"]:
            errors.append(f"Changed bytes: {entry['path']}")

    baseline = root / "materials/experiment_baseline"
    release = baseline / "runs/route_a/train_eval/final_review"
    with (release / "weights_index.csv").open(encoding="utf8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    expected_methods = {
        "tied_exact", "tied_perturbed", "tied_xavier", "transformer_raw",
        "transformer_pair", "transformer_prepared", "transformer_prepared_small",
    }
    expected = {
        (arm, method, str(seed))
        for arm in ("T_CONST", "T_VAR")
        for method in expected_methods
        for seed in range(2001, 2006)
    }
    actual = {(r["arm"], r["method"], r["seed"]) for r in rows}
    if len(rows) != 70 or actual != expected:
        errors.append("Weight index does not match the 70 required configurations.")
    weight_bytes = 0
    for row in rows:
        p = (release / row["file"]).resolve()
        if not p.is_relative_to(release.resolve()) or not p.is_file():
            errors.append(f"Missing or unsafe weight: {row['file']}")
            continue
        weight_bytes += p.stat().st_size
        if digest(p) != row["weights_sha256"]:
            errors.append(f"Weight index digest differs: {row['file']}")
        try:
            with zipfile.ZipFile(p) as archive:
                if archive.testzip() is not None:
                    errors.append(f"Corrupt NPZ member: {row['file']}")
                if not archive.namelist() or any(not n.endswith(".npy") for n in archive.namelist()):
                    errors.append(f"Unexpected NPZ members: {row['file']}")
        except (OSError, zipfile.BadZipFile) as exc:
            errors.append(f"Cannot read NPZ {row['file']}: {exc}")

    print(json.dumps({
        "status": "passed" if not errors else "failed",
        "manifest_files_checked": len(manifest["files"]),
        "weight_configurations": len(rows),
        "weight_bytes": weight_bytes,
        "errors": errors,
        "scope": "file identities and archive integrity; model forward is N0",
    }, ensure_ascii=False, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
