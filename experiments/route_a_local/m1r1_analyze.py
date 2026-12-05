"""Rebuild the mechanism figures and tables from saved predictions and reference solutions."""
import csv
import json
from pathlib import Path
from m1r1_run import OUT, OLD, ROOT, digest
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

FIG=OUT/"figures"
TABLE=OUT/"tables"
COLORS=["#2b6f94","#b85624","#528541","#82558f"]


def records(filename):
    return json.loads((OUT/filename).read_text(encoding="utf8"))


def csvfile(name,rows):
    with (TABLE/(name+".csv")).open("w",encoding="utf8",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def save(fig,name):
    fig.savefig(FIG/(name+".png"),dpi=180)
    fig.savefig(FIG/(name+".pdf"))
    plt.close(fig)


def indexed(r,key):
    return np.array([v[key] for v in r])


def periodic():
    rs=records("m1_records.json")
    with np.load(OUT/"m1_arrays.npz") as arr,np.load(OUT/"m1_finite.npz") as f:
        grid=[r for r in rs if r["case"].startswith("grid_") and r["method"]=="raw"]
        hp=records("m1_precision.json")
        selected=[]
        baseline=[]
        for name in sorted({r["case"] for r in rs}):
            y=arr[name+"_labels"]
            p=len(y)
            pred=arr[name+"_baseline_prediction"].reshape(5,-1,p)
            for j,m in enumerate(arr["baseline_order"]):
                for cyc in [t for t in [1,4,16,64,256] if t<=pred.shape[1]]:
                    err=y-pred[j,cyc-1]
                    baseline.append(dict(case=name,method=m,cycle=cyc,nmse=err@err/(y@y),rmse=np.sqrt(np.mean(err**2))))
            np.testing.assert_array_equal(pred[3,1:],np.broadcast_to(y,pred[3,1:].shape))
            assert np.max(abs(pred[4].ravel()[2:]-np.tile(y,pred.shape[1])[2:]))<1e-12
        for r in rs:
            err=arr[r["raw_array"]]
            lim=arr[r["limit_array"]]
            y=arr[r["case"]+"_labels"]
            for cyc in [t for t in (1,4,16,64,256) if t<=len(err)]:
                e=err[cyc-1]
                selected.append(dict(case=r["case"],kernel=r["kernel"],branch=r["method"],cycle=cyc,
                    phase_residual=json.dumps(e.tolist()),nmse=float(e@e/(y@y)),
                    limit_signed=json.dumps(lim.tolist()),max_gap_to_limit=np.max(abs(e-lim))))
        csvfile("m1_selected_cycles",selected)
        csvfile("m1_baselines",baseline)
        summaries=[]
        fig,axs=plt.subplots(2,3,figsize=(11,6.8),layout="constrained")
        for ax,p in zip(axs.flat,[3,4,5,6,8,12]):
            for i,a in enumerate([.5,1.,2.]):
                block=[r for r in grid if r["period"]==p and r["amplitude"]==a]
                # Norm of the measured terminal cycle for every point.
                obs=[np.linalg.norm(arr[r["raw_array"]][-1]) for r in block]
                lim=[np.linalg.norm(arr[r["limit_array"]]) for r in block]
                xs=indexed(block,"mismatch")
                ax.scatter(xs,lim,s=23,facecolors="none",edgecolors=COLORS[i],alpha=.85,label=f"A={a:g}, limit")
                ax.scatter(xs,obs,s=18,marker="x",color=COLORS[i],alpha=.8,label=f"A={a:g}, cycle 256")
                summaries.append(dict(period=p,amplitude=a,n=16,compatible=sum(r["compatible"] for r in block),
                    incompatible=sum(not r["compatible"] for r in block),unresolved=0,min_limit=min(lim),max_limit=max(lim),
                    max_transient=max(r["transient"] for r in block),max_cycle256=max(obs),
                    max_hp_gap=max(r["hp_limit_gap"] for r in block)))
            ax.set(title=f"P = {p}",xscale="symlog",yscale="symlog",xlabel="Target mismatch",ylabel="Phase residual norm")
            ax.set_xscale("symlog",linthresh=1e-13)
            ax.set_yscale("symlog",linthresh=1e-13)
            if p in (3,4):
                ax.set_xscale("linear")
                ax.set_xlim(-1e-16,2.05e-15)
                ax.set_xticks([0,1e-15,2e-15],["0","1e−15","2e−15"])
                ax.set_yticks([0,1e-12,1e-8,1e-4,1],["0","1e−12","1e−8","1e−4","1"])
        handles,labels=axs[0,0].get_legend_handles_labels()
        fig.legend(handles,labels,loc="outside lower center",ncols=3,fontsize=8)
        save(fig,"m1_period_amplitude")
        csvfile("m1_grid_18",summaries)
        fig,axs=plt.subplots(2,2,figsize=(9,6),layout="constrained")
        for col,case in enumerate(["integer_three","integer_six"]):
            for j,field in enumerate(["mismatch","steady_norm"]):
                ax=axs[j,col]
                order=["linear","affine1","affine16","exp8"]
                for i,m in enumerate(["raw","source"]):
                    values=[next(r[field] for r in rs if r["case"]==case and r["kernel"]==k and r["method"]==m) for k in order]
                    ax.scatter(np.arange(4)+(i-.5)*.13,values,color=COLORS[i],marker=["o","x"][i],label=m)
                ax.set(xticks=range(4),xticklabels=["linear","affine /1","affine /16","exp /8"],
                       title=f"Integer orbit, P = {3 if col==0 else 6}",ylabel=["Target mismatch","Steady residual norm"][j])
                ax.legend()
        save(fig,"m1_integer_kernels")
        for case,p in [("integer_three",3),("integer_six",6)]:
            fig,axs=plt.subplots(2,4,figsize=(14,6),layout="constrained",sharex=True,sharey=True)
            truth=arr[case+"_labels"]
            for i,n in enumerate([12,24]):
                for j,branch in enumerate(["raw","row_raw","source","row_source"]):
                    ax=axs[i,j]
                    for depth in [1,2,4,8,16,24]:
                        v=f[f"{case}_{branch}_{n}_{depth}"][-p:]
                        ax.plot(np.arange(1,p+1),truth-v,alpha=.7,label=str(depth))
                    err=arr[f"{case}_affine16_{branch.replace('row_','')}_residual"].ravel()[n-p:n]
                    ax.plot(np.arange(1,p+1),err,"k--",lw=1.7,label="fixed point")
                    ax.set(title=f"{branch}, T={n}",xlabel="Phase",ylabel="Signed prediction error")
            fig.legend(*axs[0,0].get_legend_handles_labels(),loc="outside lower center",ncols=7)
            save(fig,"m1_finite_"+case)
        fig,axs=plt.subplots(1,2,figsize=(9,4.3),layout="constrained")
        for ax,k in zip(axs,["affine16","exp8"]):
            group=[r for r in rs if r["case"].startswith("init_") and r["kernel"]==k and r["method"]=="raw"]
            colors=[np.log10(r["feature_singular"][-1]) for r in group]
            scatter=ax.scatter(indexed(group,"mismatch"),indexed(group,"tail_norm"),c=colors,cmap="viridis",
                               label="Cycle 64",marker="o",s=18,alpha=.75)
            ax.scatter(indexed(group,"mismatch"),indexed(group,"steady_norm"),c=colors,cmap="viridis",
                       label="Steady limit",marker="x",s=26)
            ax.set(title=k,xlabel="Target mismatch",ylabel="Phase residual norm")
            ax.set_xscale("symlog",linthresh=1e-13)
            ax.set_yscale("symlog",linthresh=1e-13)
            if k=="exp8":
                ax.set_xscale("linear")
                ax.set_xlim(-1,1)
                ax.set_xticks([0],["0"])
            ax.legend(fontsize=8)
            fig.colorbar(scatter,ax=ax,label="log10 minimum feature singular value")
        save(fig,"m1_initial_conditions")
        directed=[]
        for case in ["six_zero","six_below","six_null","six_above"]:
            r=next(r for r in rs if r["case"]==case and r["method"]=="raw")
            directed.append(dict(case=case,mismatch=r["mismatch"],limit_signed=json.dumps(arr[r["limit_array"]].tolist()),
                                  cycle256_signed=json.dumps(arr[r["raw_array"]][-1].tolist()),transient=r["transient"]))
        csvfile("m1_directed_six",directed)
        rows=[]
        for p in (5,6,8,12):
            for j in range(16):
                for a in (.5,1.):
                    m=float(hp[f"grid_P{p}_j{j}_A{a:g}"]["mismatch"])
                    doubled=float(hp[f"grid_P{p}_j{j}_A{2*a:g}"]["mismatch"])
                    rows.append(dict(period=p,phase_index=j,amplitude=a,ratio=doubled/m))
        csvfile("m1_cubic_doubling",rows)
        m1=dict(trajectory_count=len({r["case"] for r in rs}),branch_count=len(rs),grid_count=len(grid),
                grid_compatible=sum(r["compatible"] for r in grid),grid_source_compatible=sum(r["compatible"] for r in rs if r["case"].startswith("grid") and r["method"]=="source"),
                grid_mp90=len(hp),cubic_pairs=len(rows),max_ratio_error=max(abs(r["ratio"]-8) for r in rows),
                max_all_short_gap=max(r["short_gap"] for r in rs),max_grid_hp_signed_limit_gap=max(r["hp_limit_gap"] for r in grid),
                max_recurrence_gap=max(r["recurrence_gap"] for r in rs),close_pairs=sum(bool(r["close_pairs"]) for r in rs),
                max_short_backward=max(r["backward"] for r in rs),mp_rechecked_flagged_cases=len({r["case"] for r in grid if r["flags"]}),
                signed_integer_exp_cycle256={r["case"]+"_"+r["method"]:r["transient"] for r in rs if r["case"].startswith("integer") and r["kernel"]=="exp8"})
        return m1


def recovery():
    rs=records("r1_records.json")
    audit=records("r1_audit.json")
    by={(r["case"],r["n"],r["method"]):r for r in rs}
    hist=["persistent","decay_0.2_0.3","rank_one"]
    with np.load(OUT/"r1_arrays.npz") as arr:
        fig,ax=plt.subplots(1,3,figsize=(12.8,4.2),layout="constrained")
        for panel,case,title in zip(ax,hist,["Persistent coverage","Decaying coverage","Rank-one orbit"]):
            tr=arr[case+"_trace"]
            for col,label in [(2,"Pre-update online"),(16,"Frozen early query"),(15,"Frozen operator")]:
                panel.plot(tr[:,0],abs(tr[:,col]),label=label)
            snaps=[r for r in rs if r["case"]==case and r["method"]=="ols"]
            panel.scatter(indexed(snaps,"n"),indexed(snaps,"operator"),s=19,c="black",marker="+",label="OLS operator")
            panel.set(xscale="log",xlabel="Number of revealed labels",ylabel="Absolute error or operator norm",title=title)
            panel.set_yscale("symlog",linthresh=1e-14)
        fig.legend(*ax[0].get_legend_handles_labels(),loc="outside lower center",ncols=4)
        save(fig,"r1_frozen")
        fig,axs=plt.subplots(2,2,figsize=(10,6.4),layout="constrained")
        for case,label in zip(hist[:2],["Persistent","Decaying"]):
            tr,win=arr[case+"_trace"],arr[case+"_window"]
            for ax,data,y,label_y in [(axs[0,0],win,1,"Minimum window Gram eigenvalue"),(axs[0,1],win,3,"Window projection product"),
                                    (axs[1,0],tr,10,"Minimum prefix Gram singular value"),(axs[1,1],tr,20,"Full prefix projection product")]:
                value=data[:,y]**2 if y==10 else data[:,y]
                ax.plot(data[:,0],value,label=label)
                ax.set(xscale="log",xlabel="Prefix length",ylabel=label_y)
                ax.set_yscale("symlog",linthresh=1e-14)
        axs[0,0].legend()
        save(fig,"r1_coverage_windows")
        family=[]
        for case in sorted(audit):
            if not case.startswith("decay"):
                continue
            _,rho,a=case.split("_")
            for n in [2,4,8,16,32,64,120,256,399]:
                r=by[case,n,"single"]
                h=audit[case]["hp_closed_form"]
                family.append(dict(rho=float(rho),initial_ratio=float(a),n=n,operator=r["operator"],
                    relative_operator=r["relative_operator"],circle_nmse=r["circle_nmse"],circle_rmse=np.sqrt(r["circle_mse"]),
                    signed_early=r["p1"],abs_next=abs(r["next"]),ols_operator=by[case,n,"ols"]["operator"],
                    hp_operator_at_n=h[str(n)]["operator"],hp_product=h[str(n)]["product"],
                    hp_operator_at_2048=h["2048"]["operator"],remaining_log_bound=h["tail_log_bound_after_2048"],
                    true_log10_angle=h[str(n)]["log10_pair_angle"],first_fp64_exact_collinear=audit[case]["numerical_first_adjacent_exact_collinear"]))
        csvfile("r1_decay_grid",family)
        fig,axs=plt.subplots(1,2,figsize=(10,4.3),layout="constrained")
        for j,a in enumerate([.1,.3,.7,.9]):
            g=sorted([r for r in family if r["initial_ratio"]==a and r["n"]==399],key=lambda r:r["rho"])
            for ax,metric,yl in zip(axs,["operator","abs_next"],["Frozen operator norm","Natural next-step absolute error"]):
                ax.plot(indexed(g,"rho"),indexed(g,metric),"o-",color=COLORS[j],label=f"a/b = {a}")
                ax.set(xlabel="Decay parameter ρ",ylabel=yl)
        axs[1].ticklabel_format(style="sci",axis="y",scilimits=(0,0))
        fig.legend(*axs[0].get_legend_handles_labels(),loc="outside lower center",ncols=4)
        save(fig,"r1_decay_family")
        fig,axs=plt.subplots(1,2,figsize=(10,4.1),layout="constrained")
        for ax,n in zip(axs,[64,399]):
            for arm,name in zip(["early_alternating","late_alternating","early_blocked","uniform_random"],
                                ["Early, alternating","Late, alternating","Early, blocked","Uniform replay"]):
                ks=[0,2,8,32]
                ax.plot(ks,[by[hist[1],n,f"{arm}_{k}"]["operator"] for k in ks],"o-",label=name)
            ax.set(xlabel="Additional updates",ylabel="Operator norm",title=f"Frozen after {n} labels",xticks=ks)
        fig.legend(*axs[0].get_legend_handles_labels(),loc="outside lower center",ncols=4)
        save(fig,"r1_replay_content_order")
    chosen=[r for r in rs if r["case"] in hist and r["n"]==399]
    csvfile("r1_anchors",[dict(case=r["case"],method=r["method"],updates=r["updates"],operator=r["operator"],prefix_observed=r["prefix_observed"],
        complement=r["prefix_complement"],early=r["p1"],next=r["next"],circle_rmse=np.sqrt(r["circle_mse"])) for r in chosen])
    original=ROOT/"runs/route_a/m1r1_archive"
    old=json.loads((original/"residual_operator_summary.json").read_text())
    now=json.loads((original/"reproduced/metrics.json").read_text())
    histgap=max(np.max(abs(np.array(now["cases"][c][k])-old["cases"][c][k])) for c in old["cases"] for k in old["cases"][c])
    assert now["acceptance"]["all_checks_passed"] and histgap<1e-12
    return dict(trajectory_count=len(audit),freeze_count=len(rs),short_windows=len(audit)*(399-6+1),upstream_max_field_gap=histgap,
        rls_pair_count=len(audit)*9*2,rls_max_ridge_gap=max(r["max_rls_ridge_gap"] for r in audit.values()),
        rls_flags=sum(len(r["rls_flags"]) for r in audit.values()),circle_max_gap=max(r["circle_identity_gap"] for r in rs),
        ledger_max_gap=max(r["max_ledger_gap"] for r in audit.values()),max_exact_product_gap=max(r.get("max_closed_form_operator_gap",0.) for r in audit.values()),
        max_ols_online_after_two=max(r["max_ols_online_after_t2"] for r in audit.values()),
        family_final_operator_range=[f([r["operator"] for r in family if r["n"]==399]) for f in [min,max]],
        family_final_ols_max=max(r["ols_operator"] for r in family if r["n"]==399),
        decay_anchor_399={r["method"]:r["operator"] for r in chosen if r["case"]==hist[1]},
        decay_anchor_fp64_collinear=audit[hist[1]]["numerical_first_adjacent_exact_collinear"],
        decay_anchor_n399_exact_angle=audit[hist[1]]["hp_closed_form"]["399"]["pair_angle"],
        rank1_ols_399={k:by["rank_one",399,"ols"][k] for k in ["estimate","prefix_observed","prefix_complement","operator"]})


if __name__=="__main__":
    FIG.mkdir(exist_ok=True)
    TABLE.mkdir(exist_ok=True)
    for job in ("m1","r1"):
        check=records(job+"_manifest.json")
        for filename,expected in check["files"].items():
            assert digest(OUT/filename)==expected
    summary=dict(m1=periodic(),r1=recovery())
    (OUT/"summary.json").write_text(json.dumps(summary,indent=2,allow_nan=False),encoding="utf8")
    print(json.dumps(summary,indent=2))
