"""Offline CPU acceptance using synthetic, non-held-out data only."""
import argparse
import json
import os
import platform
import sys
import time
from pathlib import Path
import numpy as np
import torch
from train_data import make_dataset
from train_eval_data import ROOT, noisy, sha, save_npz, atomic_json
from train_eval_stats import metrics, summarize, draw_indices, paired_contrast, MODELS
from train_eval_interventions import permutation_maps, evaluate_prefix, variant
from train_eval_run import bench, tabulate
from train_models import make_model, prepare
from train_refs import predict_frozen


def verify(out, refs):
    out.mkdir(parents=True, exist_ok=True)
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    start = time.perf_counter()
    # One low-energy and one high-energy prompt. The two valid aggregation rules reverse order.
    y = np.array([1.,10.]).reshape(1,2,1,1,1)
    a = y + np.array([1.,0.]).reshape(y.shape)
    b = y + np.array([0.,2.]).reshape(y.shape)
    am = summarize(metrics(a,y,slice(None)))
    bm = summarize(metrics(b,y,slice(None)))
    assert am["nmse"]>bm["nmse"] and am["energy_weighted_nmse"]<bm["energy_weighted_nmse"]
    yf = y.copy()
    yf[0,0] = 0.
    zm = summarize(metrics(a,yf,slice(None)))
    assert zm["zero_energy"] == 1 and zm["rmse"] is not None
    af = a.copy()
    af[0,1] = np.nan
    fm = summarize(metrics(af,y,slice(None)))
    assert fm["nmse"] is None and fm["planned"]==2 and fm["failed"]==1
    rng = np.random.default_rng(671519)
    delta = rng.normal(size=(5,4,3,9))
    idx = draw_indices(4,3,5)
    bc = paired_contrast(delta,np.zeros_like(delta),idx)["complete"]
    slow = []
    # Independent scalar indexing check of all three sampling factors and condition binding.
    for rep in range(100):
        seeds = idx["optimizer_seed"][rep]
        qsel = idx["q"][rep]
        isel = idx["direction"][rep]
        slow.append(np.mean([delta[s,q,isel[j]].mean() for s in seeds for j,q in enumerate(qsel)]))
    first100 = {k:v[:100] for k,v in idx.items()}
    fast = paired_contrast(delta,np.zeros_like(delta),first100)["complete"]
    np.testing.assert_allclose(fast["marginal_ci95"],np.quantile(slow,[.025,.975]),atol=2e-15)
    np.testing.assert_allclose(bc["estimate"],float(delta.mean()))
    assert paired_contrast(delta,np.zeros_like(delta),first100,failed=True)["complete"] is None
    assert len(bc["leave_one_seed"])==5
    save_npz(out/"bootstrap_fixture_draws.npz",idx)
    save_npz(out/"fixture_statistics.npz",dict(truth=y,pred_a=a,pred_b=b,paired_delta=delta))
    # Distinct fixture stream. No test/sealed archive access.
    data = make_dataset("pilot_validation","T_VAR",nq=2,nd=2)
    states = data["states"]
    flat = states.reshape(-1,130,4)
    x = torch.from_numpy(flat[:8,:33].copy()).float()
    lock = json.loads(refs.read_text(encoding="utf8"))
    alg = predict_frozen(x.double().numpy(),"T_VAR",lock)
    cutoff = 13
    changed = x.clone()
    changed[:,cutoff+1:] = -.33
    numeric, costs = {}, []
    maps = torch.from_numpy(permutation_maps(2,4,32,77).reshape(-1,32).astype(np.int64))
    with torch.inference_mode():
        for name in MODELS:
            model = make_model(name,17).eval()
            original = model(x)
            assert original.shape==(8,32,4)
            prefix_gap = float((model(changed)[:,:cutoff]-original[:,:cutoff]).abs().max())
            assert prefix_gap < 2e-6
            numeric[name] = dict(causal_future_gap=prefix_gap)
            costs.extend(bench(model,name,flat[:8],"cpu"))
            if name in ("transformer_raw","transformer_pair"):
                continue
            values = {op:evaluate_prefix(model,name,x,maps,op,prepare)
                      for op in ("intact","lambda_zero","lambda_permute","lambda_roundtrip","shifted_zero")}
            np.testing.assert_array_equal(values["intact"]["model"],values["lambda_roundtrip"]["model"])
            np.testing.assert_allclose(values["intact"]["model"],original[:,-1].numpy(),atol=2e-6)
            for k in ("intact","lambda_zero","lambda_permute"):
                diff = values[k]["matched_logZ"][:,0]-values[k]["matched_logZ"][:,1]
                np.testing.assert_allclose(diff,0,atol=2e-12)
            if name != "tied_exact":
                continue
            np.testing.assert_allclose(values["intact"]["model"],alg["row_source_d4_b1"][:,-1],atol=2e-6)
            np.testing.assert_allclose(values["lambda_zero"]["analytic_matched"],alg["row_raw_d4_b1"][:,-1],atol=2e-6)
            np.testing.assert_allclose(values["lambda_zero"]["model"],values["lambda_zero"]["analytic_hard_zero"],atol=2e-6)
            wrong_gap = float(np.max(np.abs(values["lambda_zero"]["model"]-values["lambda_zero"]["analytic_matched"])))
            assert wrong_gap > 1e-5
            numeric[name].update(wrong_bos_output_gap=wrong_gap,
                exact_reference_gap=float(np.max(np.abs(values["intact"]["model"]-alg["row_source_d4_b1"][:,-1]))))
            save_npz(out/"fixture_interventions.npz", {op+"__"+k:a for op,v in values.items() for k,a in v.items()})
        # Exactly constant supplied lambda, as distinct from float32 rounding on physical trajectories.
        f = prepare(x)
        f[:,:,20] = 1.
        f[:,1:,21] = 1.
        np.testing.assert_array_equal(variant(f,4,"lambda_permute",maps).numpy(),f.numpy())
    const = make_dataset("pilot_validation","T_CONST",nq=2,nd=2)
    raw = const["states"]
    noise = rng.normal(size=raw.shape)
    ob,yt,alt = noisy(raw,const["Q"],noise,"observation",.02)
    np.testing.assert_allclose(yt-alt,.02*noise[...,2:,:],atol=1e-14)
    ob,yt,alt = noisy(raw,const["Q"],noise,"process",.02)
    np.testing.assert_allclose(yt-alt,.02*noise[...,2:,:],atol=1e-14)
    np.testing.assert_array_equal(ob[...,:2,:],raw[...,:2,:])
    for mode in ("process","observation"):
        ob,_,_=noisy(raw,const["Q"],noise,mode,0.)
        np.testing.assert_allclose(ob,raw,atol=1e-13)
    tabulate(out/"cpu_fixture_costs.csv",costs)
    atomic_json(out/"acceptance.json",dict(status="pass",scope="synthetic + pilot_validation CPU; no formal training or test",
                   ranking_flip=dict(method_a=am,method_b=bm),zero_energy=zm,numerical_failure=fm,
                   bootstrap=bc,models=numeric,benchmarks=len(costs),elapsed_s=time.perf_counter()-start,
                   python=sys.version,platform=platform.platform(),torch=torch.__version__,numpy=np.__version__,
                   evaluator={p.name:sha(p) for p in Path(__file__).parent.glob("train_eval*.py")}))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,default=ROOT/"fixture")
    parser.add_argument("--refs",type=Path,default=ROOT.parent/"train_refs_002"/"lock.json")
    args=parser.parse_args()
    verify(args.out,args.refs)
