"""Release-only split fingerprints. No scores or raw states enter the training process."""
import numpy as np
from train_data import digest_array
from train_eval_data import sha, atomic_json


def verify_splits(training_root, sealed_root, arms, public, output):
    all_keys={}
    for arm in arms:
        panels={}
        for name in ("train","validation","test","seen",*(["ood"] if arm=="T_VAR" else [])):
            research=name in ("test","seen","ood")
            f=(sealed_root if research else training_root/"data")/f"{name}_{arm}.npz"
            if research and sha(f)!=public["archives"][f.name]["sha256"]:
                raise ValueError("changed sealed split "+str(f))
            with np.load(f,allow_pickle=False) as z:
                Q=z["Q"]
                direction=z["directions"]
            panel={digest_array(q):[digest_array(d) for d in ds] for q,ds in zip(Q,direction)}
            if len(panel)!=len(Q) or any(len(ds)!=len(set(ds)) for ds in panel.values()):
                raise ValueError("duplicate Q or direction "+arm+" "+name)
            panels[name]=panel
        train,val,test,seen=[panels[n] for n in ("train","validation","test","seen")]
        if (set(train)&set(test)) or (set(val)&set(test)) or (set(train)&set(val)):
            raise ValueError("overlapping Q split "+arm)
        if train.keys()!=seen.keys() or any(set(train[q])&set(seen[q]) for q in train):
            raise ValueError("seen-Q/new-direction panel mismatch "+arm)
        if "ood" in panels:
            ood=panels["ood"]
            if test.keys()!=ood.keys() or any(set(test[q])&set(ood[q]) for q in test):
                raise ValueError("OOD is not the same held-out Q with new directions")
        all_keys[arm]=panels
    if len(arms)==2:
        first,second=all_keys["T_CONST"],all_keys["T_VAR"]
        for name in ("train","validation","test","seen"):
            if list(first[name])!=list(second[name]):
                raise ValueError("arm Q pairing mismatch "+name)
            for q,ds in first[name].items():
                other=second[name][q]
                common=min(len(ds),len(other))
                if ds[:common]!=other[:common]:
                    raise ValueError("arm base directions mismatch "+name)
    atomic_json(output/"split_fingerprints.json",all_keys)
    return {arm:{panel:len(qs) for panel,qs in panels.items()} for arm,panels in all_keys.items()}
