"""Frozen finite-horizon pilot. Mathematical proofs are separate from numerical evidence."""
import argparse
import csv
import gzip
import hashlib
import json
import time
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import mpmath as mp
import process_fixture as fixture
import ckd_reference as ckd
from metrics import trajectory_metrics

def _write_csv(path,rows):
    if not rows:return
    with Path(path).open("w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader();writer.writerows(rows)

class _EvidenceCheckpoint:
    """Preserve successful prefixes and the active case when a run raises."""
    def __init__(self,out,phase,tables,hashes=None):
        self.out=Path(out);self.phase=phase;self.tables=tables;self.hashes=hashes
        self.context={"seed":None,"b":None,"H":None,"dtype":None,"L":None}
    def __enter__(self):
        return self
    def record(self,status,error=None):
        row={"phase":self.phase,**self.context,"status":status,
             "saved_rows":{name:len(rows) for name,rows in self.tables.items()}}
        if error is not None:
            row["error"]=f"{type(error).__name__}: {error}"
        with (self.out/"case_status.jsonl").open("a") as f:
            f.write(json.dumps(row)+"\n");f.flush()
    def __exit__(self,kind,error,tb):
        if error is not None:
            self.record("failed",error)
        for name,rows in self.tables.items():
            _write_csv(self.out/name,rows)
        if self.hashes is not None:
            (self.out/"trajectory_hashes.jsonl").write_text(
                "".join(json.dumps(x)+"\n" for x in self.hashes))
        return False

def _choices(config,smoke):
    if smoke:
        return config["smoke"]["horizons"],config["smoke"]["amplitudes"],config["smoke"]["seeds"]
    return config["horizons"],config["amplitudes"],list(range(config["seeds"][0],config["seeds"][1]+1))

def _case(seed,b,h):
    p=fixture.system();eps=fixture.innovations(seed,h,F(b))
    xs=fixture.simulate_process(p["A1"],p["A2"],p["x0"],p["x1"],eps)
    z=[xs[t]+xs[t-1] for t in range(1,h+1)]
    y=xs[2:]
    return p,eps,xs,z,y

def run_statistics(config,out,smoke=False):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    horizons,amplitudes,seeds=_choices(config,smoke)
    maximum=max(horizons)
    (out/"innovation_streams.json").write_text(json.dumps(
        {str(s):fixture.symbol_stream(s,maximum) for s in seeds},separators=(",",":"))+"\n")
    summaries=[];hashes=[];max_energy=0.;max_observation=0.
    columns=["seed","b","t","state_energy","log_kappa","clean_sq","observed_sq","noise_sq",
             "cross","normalized_clean_sq","normalized_noise_sq","hs_error_sq_after",
             "energy_defect","zero_predictor_sq"]
    with _EvidenceCheckpoint(out,"statistics",{"statistics.csv":summaries},hashes) as audit:
        with gzip.open(out/"per_timestep.csv.gz","wt",newline="") as raw:
            writer=csv.DictWriter(raw,fieldnames=columns);writer.writeheader()
            for b in amplitudes:
                for seed in seeds:
                    audit.context={"seed":seed,"b":b,"H":maximum,"dtype":"float64","L":None}
                    p,eps,xs,z,y=_case(seed,b,maximum)
                    v=ckd.predict_prefix(np.asarray(z,float),np.asarray(y[:-1],float),np.asarray(p["G"],float))
                    m=trajectory_metrics(p,xs,eps,v)
                    if not np.isfinite(v).all():raise ArithmeticError("non-finite statistical reference")
                    hashes.append({"seed":seed,"b":b,"H":maximum,"exact_state_sha256":fixture.exact_state_hash(xs)})
                    max_energy=max(max_energy,float(np.max(np.abs(m["energy_defect"]))))
                    max_observation=max(max_observation,float(np.max(np.abs(m["observation_identity_defect"]))))
                    for t in range(maximum):
                        row={"seed":seed,"b":b,"t":t+1,"state_energy":m["state_energy"][t],
                             "log_kappa":m["state_energy"][t],"hs_error_sq_after":m["hs_error_sq"][t+1]}
                        for k in ["clean_sq","observed_sq","noise_sq","cross","normalized_clean_sq",
                                  "normalized_noise_sq","energy_defect","zero_predictor_sq"]:
                            row[k]=m[k][t]
                        writer.writerow(row)
                    for h in horizons:
                        kap=m["kappa"][:h];suffix=np.maximum.accumulate(kap[::-1])[::-1]
                        cert=float(p["a0"])*suffix[0]
                        cert+=sum(suffix[s+1]/kap[s]*float(F(b)**2) for s in range(h-1))
                        ell=m["normalized_clean_sq"][:h];qnoise=m["normalized_noise_sq"][:h]
                        worst_log=(1+(h-1)*float(F(b)))**2
                        summaries.append({
                            "seed":seed,"b":b,"H":h,
                            "mean_clean_sq":float(np.mean(m["clean_sq"][:h])),
                            "mean_observed_sq":float(np.mean(m["observed_sq"][:h])),
                            "mean_noise_sq":float(np.mean(m["noise_sq"][:h])),
                            "mean_cross":float(np.mean(m["cross"][:h])),
                            "mean_normalized_clean_sq":float(np.mean(ell)),
                            "last_clean_sq":float(m["clean_sq"][h-1]),
                            "last_observed_sq":float(m["observed_sq"][h-1]),
                            "final_hs_error_sq":float(m["hs_error_sq"][h]),
                            "mean_zero_predictor_sq":float(np.mean(m["zero_predictor_sq"][:h])),
                            "max_state_energy":float(np.max(m["state_energy"][:h])),
                            "suffix_certificate_mean":cert/h,
                            "worst_case_certificate_mean":float(np.exp(worst_log)*(float(p["a0"])+(h-1)*float(F(b)**2))/h),
                            "strict_past_slack":float(float(p["a0"])+np.sum(qnoise[:-1])-np.sum(ell)),
                            "max_energy_defect":float(np.max(np.abs(m["energy_defect"][:h]))),
                            "max_observation_identity_defect":float(np.max(np.abs(m["observation_identity_defect"][:h])))
                        })
                    audit.record("ok")
                print(f"statistics amplitude={b}, trajectories={len(seeds)}, maxH={maximum}",flush=True)
        _write_csv(out/"statistics.csv",summaries)
        (out/"trajectory_hashes.jsonl").write_text("".join(json.dumps(x)+"\n" for x in hashes))
        grouped=[]
        for b in amplitudes:
            for h in horizons:
                rows=[r for r in summaries if r["b"]==b and r["H"]==h]
                agg={"b":b,"H":h,"replicates":len(rows)}
                for name in ["mean_clean_sq","mean_observed_sq","mean_noise_sq","mean_cross",
                             "mean_normalized_clean_sq","last_clean_sq","final_hs_error_sq",
                             "mean_zero_predictor_sq","max_state_energy","suffix_certificate_mean",
                             "worst_case_certificate_mean"]:
                    vals=np.asarray([r[name] for r in rows],float)
                    agg[name]=float(np.mean(vals))
                    agg[name+"_se"]=float(np.std(vals,ddof=1)/np.sqrt(len(vals))) if len(vals)>1 else 0.
                grouped.append(agg)
        _write_csv(out/"statistics_summary.csv",grouped)
        (out/"statistics_checks.json").write_text(json.dumps({
            "unique_seed_streams":len(seeds),"amplitudes":len(amplitudes),"horizon_cells":len(horizons),
            "per_cell_replicates":len(seeds),"raw_rows":maximum*len(seeds)*len(amplitudes),
            "max_independent_HS_energy_identity_defect":max_energy,
            "max_observed_risk_identity_defect":max_observation,
            "min_strict_past_slack":min(r["strict_past_slack"] for r in summaries),
            "confidence_note":"SE uses independent trajectories; time indices and paired parameter cells are dependent.",
            "statistics_reference":"float64 on exact-rational-generated inputs; selected same-data mp80/mp160 panel assesses numerical scale."
        },indent=2)+"\n")
        return summaries

def _norm_diff(a,b):
    with mp.workdps(200):
        return float(ckd.mp_norm(ckd.mp_vector_difference(a,b)))

def run_precision(config,out,smoke=False):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    if smoke:
        horizons=config["smoke"]["horizons"];amps=config["smoke"]["amplitudes"];seeds=config["smoke"]["seeds"]
    else:
        horizons=config["horizons"];amps=config["precision_amplitudes"];seeds=config["precision_seeds"]
    maximum=max(horizons)
    dps1,dps2=config["reference_decimal_digits"]
    endpoint_rows=[];layer_rows=[];ref_rows=[]
    with _EvidenceCheckpoint(out,"precision",{
        "precision_endpoints.csv":endpoint_rows,"precision_layers.csv":layer_rows,
        "reference_stability.csv":ref_rows}) as audit:
        for b in amps:
            for seed in seeds:
                audit.context={"seed":seed,"b":b,"H":maximum,"dtype":"reference","L":None}
                p,eps,xs,z,y=_case(seed,b,maximum)
                qref=ckd.mp_weights(z,p["G"],dps1)
                vref=ckd.mp_forward(qref,y[:-1],dps1)
                vhigh=ckd.mp_reference(z,y[:-1],p["G"],dps2)
                distance=ckd.mp_max_distance(vref,vhigh)
                if distance>float(config["reference_stability_tolerance"]):
                    raise ArithmeticError(f"reference digits insufficient: {seed=} {b=} {distance=}")
                ref_rows.append({"seed":seed,"b":b,"H":maximum,"digits_low":dps1,"digits_high":dps2,
                                 "max_coordinate_difference":distance,"exact_state_sha256":fixture.exact_state_hash(xs)})
                for h in horizons:
                    audit.context.update(H=h,dtype="reference",L=None)
                    qh=[row[:h] for row in qref[:h]]
                    layer_values=sorted({0,1,(h-1)//2,h-1})
                    ideal_layers={}
                    for ell in layer_values:
                        ideal_layers[ell]=vref[:h] if ell>=h-1 else ckd.mp_layers(qh,y[:h-1],ell,dps1)
                    kap=np.exp(np.einsum("ti,ij,tj->t",np.asarray(z[:h],float),np.asarray(p["G"],float),np.asarray(z[:h],float)))
                    for mode in config["precision_modes"]:
                        audit.context.update(dtype=mode,L=None)
                        dtype=np.dtype(mode)
                        q=ckd.prepare_weights(np.asarray(z[:h],float),np.asarray(p["G"],float),dtype)
                        labels=np.asarray(y[:h-1],dtype=dtype)
                        forward=ckd.forward_prepared(q,labels,dtype)
                        prepared=ckd.mp_prepared(q,labels,dps1)
                        prepared_high=ckd.mp_prepared(q,labels,dps2)
                        prepared_distance=ckd.mp_max_distance(prepared,prepared_high)
                        if prepared_distance>float(config["reference_stability_tolerance"]):
                            raise ArithmeticError("prepared recurrence reference is unstable")
                        with mp.workdps(dps2):
                            rho=max((abs(ckd.mp_number(q[t,s])/qh[t][s]-1)
                                     for t in range(h) for s in range(t)),default=mp.mpf(0))
                            nu_y=mp.sqrt(sum(sum((ckd.mp_number(labels[s,j])-ckd.mp_number(y[s][j]))**2
                                                for j in range(2))/ckd.mp_number(kap[s]) for s in range(h-1)))
                        u=float(np.finfo(dtype).eps)/2
                        gamma=(h+1)*u/(1-(h+1)*u)
                        factor=np.sqrt(h*(h-1)/2)
                        hpre=factor*float(rho)
                        hop=factor*(1+float(rho))*gamma
                        totalh=hpre+hop
                        snoise=sum(float(F(b)**2)/kap[s] for s in range(h-1))
                        an=np.sqrt(float(p["a0"])+snoise)+np.sqrt(snoise)
                        nu=float(nu_y)
                        with mp.workdps(dps2):
                            lambda_abs=mp.mpf(float(np.finfo(dtype).smallest_subnormal))/2
                            nu_abs=lambda_abs*(1+gamma)*(3+float(rho))*mp.sqrt(
                                mp.mpf(2)/float(np.min(kap))*h*(h-1)*(2*h-1)/6)
                        endpoint_bound=np.sqrt(kap[-1])*(
                            np.sqrt(2/(1-2*totalh))*(totalh*an+float(nu_abs))+
                            np.sqrt((1+2*totalh)/(1-2*totalh))*nu) if totalh<.5 else float("inf")
                        row={"seed":seed,"b":b,"H":h,"dtype":mode,
                             "reference_digits_difference":distance,
                             "prepared_digits_difference":prepared_distance,
                             "preparation_error":_norm_diff(prepared[-1],vref[h-1]),
                             "arithmetic_error":_norm_diff(forward[-1],prepared[-1]),
                             "total_numerical_error":_norm_diff(forward[-1],vref[h-1]),
                             "measured_relative_weight_error":float(rho),
                             "label_storage_radius":nu,
                             "h_pre":hpre,"h_op":hop,"h_total":totalh,
                             "noisy_residual_radius_bound":an,
                             "absolute_arithmetic_radius":float(nu_abs),
                             "conditional_endpoint_bound":float(endpoint_bound),
                             "endpoint_all_finite":bool(np.isfinite(forward).all()),
                             "bound_note":"measured preparation error; IEEE round-to-nearest relative/absolute model with gradual underflow and no overflow; exp is not independently certified"}
                        endpoint_rows.append(row)
                        audit.record("ok" if row["endpoint_all_finite"] else "nonfinite")
                        for ell in layer_values:
                            audit.context.update(L=ell)
                            actual,info=ckd.layers_prepared(q,labels,ell,dtype,return_info=True)
                            cached=prepared if ell>=h-1 else ckd.mp_layers(q,labels,ell,dps1)
                            ideal=ideal_layers[ell]
                            layer_rows.append({"seed":seed,"b":b,"H":h,"dtype":mode,"L":ell,
                                "depth_error":_norm_diff(ideal[-1],vref[h-1]),
                                "preparation_error":_norm_diff(cached[-1],ideal[-1]),
                                "arithmetic_error":_norm_diff(actual[-1],cached[-1]),
                                "total_to_fixed_point":_norm_diff(actual[-1],vref[h-1]),
                                "stable_matches_forward":bool(np.array_equal(actual,forward)) if ell>=h-1 else "",
                                **info})
                            audit.record("ok" if info["all_intermediates_finite"] else "nonfinite")
                            if ell>=h-1 and info["all_intermediates_finite"] and not np.array_equal(actual,forward):
                                raise AssertionError("source deterministic stabilization mismatch")
                    print(f"precision seed={seed}, b={b}, H={h}",flush=True)
        _write_csv(out/"precision_endpoints.csv",endpoint_rows)
        _write_csv(out/"precision_layers.csv",layer_rows)
        _write_csv(out/"reference_stability.csv",ref_rows)
        return endpoint_rows

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--config",default="configs/pilot.json")
    parser.add_argument("--stage",choices=["smoke","pilot","statistics","precision"],default="smoke")
    parser.add_argument("--output")
    args=parser.parse_args()
    config_path=Path(args.config)
    config=json.loads(config_path.read_text())
    out=Path(args.output) if args.output else Path("results")/args.stage
    out.mkdir(parents=True,exist_ok=True)
    start=time.time()
    (out/"config.json").write_text(json.dumps(config,indent=2)+"\n")
    (out/"config.sha256").write_text(hashlib.sha256(config_path.read_bytes()).hexdigest()+"\n")
    if args.stage in ("smoke","pilot","statistics"):
        run_statistics(config,out,args.stage=="smoke")
    if args.stage in ("smoke","pilot","precision"):
        run_precision(config,out,args.stage=="smoke")
    (out/"run_completion.json").write_text(json.dumps({
        "stage":args.stage,"completed":True,"seconds":time.time()-start,
        "new_training":False,"reference_certification":"precision-refinement evidence, not interval certification"
    },indent=2)+"\n")
    print(json.dumps({"stage":args.stage,"seconds":time.time()-start,"output":str(out)},ensure_ascii=False))

if __name__=="__main__":main()
