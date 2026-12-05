# Route A CPU mechanism milestone

This snapshot contains the M1 periodic target, M2 shared geometry, M3 finite depth and R1 frozen recovery experiments. The measured values are in each suite's summary, independent checks and selected tables. Large per-time arrays can be regenerated with the commands below. Timing fields describe the original machine. The text protocol snapshots include the wider project plan.

## Reproduction

Use a fresh working copy to preserve these archived results. From the repository root, use Python 3.11 with NumPy, SciPy, SymPy, mpmath, matplotlib, pandas and threadpoolctl. Exact local versions are recorded in the suite manifests. On Windows PowerShell run these commands with the specified environment active.

```powershell
$env:OPENBLAS_NUM_THREADS = "1"
$env:OMP_NUM_THREADS = "1"
$env:MKL_NUM_THREADS = "1"
$env:NUMEXPR_NUM_THREADS = "1"
python experiments/route_a_local/first_batch.py --out runs/route_a/batch_002_regenerated
```

M1/R1 read batch_002. In a fresh clone the branch may already contain its compact manifest. Copy the regenerated batch files into that directory before executing the full suite. The runner validates the data files against the matching regenerated manifest.

```powershell
New-Item -ItemType Directory -Force runs/route_a/batch_002 | Out-Null
Copy-Item runs/route_a/batch_002_regenerated/* runs/route_a/batch_002/ -Force
python experiments/route_a_local/m1r1_run.py m1
python experiments/route_a_local/m1r1_run.py r1
python experiments/route_a_local/m1r1_analyze.py
python experiments/route_a_local/m1r1_verify.py
python experiments/route_a_local/replay_angles.py --batch runs/route_a/batch_002 --out runs/route_a/replay_angles_regenerated
python experiments/route_a_local/m2.py --out runs/route_a/m2_regenerated
python experiments/route_a_local/m2_report.py --out runs/route_a/m2_regenerated
python experiments/route_a_local/m2_audit.py --out runs/route_a/m2_regenerated
python experiments/route_a_local/m3.py e0 --out runs/route_a/m3_e0_regenerated
python experiments/route_a_local/m3.py run --out runs/route_a/m3_regenerated
python experiments/route_a_local/m3.py rebuild --out runs/route_a/m3_regenerated
```

The inventory records the size, SHA-256 and Git blob object ID for every selected file, excluding the inventory itself. To verify a checkout against the committed blobs, run the following command at the repository root.

```powershell
python -c "import hashlib,json,subprocess; f=json.load(open('runs/route_a/cpu_milestone/blob_manifest.json',encoding='utf-8'))['files']; assert all(hashlib.sha256(subprocess.check_output(['git','cat-file','blob','HEAD:'+x['path']])).hexdigest()==x['sha256'] for x in f); print(len(f),'blobs verified')"
```
