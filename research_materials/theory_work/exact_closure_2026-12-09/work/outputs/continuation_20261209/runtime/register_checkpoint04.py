"""Register scoped, independently reviewed results; never close a parent here."""
from pathlib import Path
import json
import hashlib

WORK = Path(__file__).resolve().parents[3]
R = WORK / 'outputs/continuation_20261209'

PACKETS = [
    ('AFAMILY_GENERAL_SIGMA', ['A-L2.3'], ['/root'],
     ['Afamily_review/source_equation_v02.json','Afamily_review/qedge_adversarial_v01.json'],
     ['Afamily/general_sigma_v02.md'],
     'For every fixed sigma>2, 0<kappa<=7(sigma-2)/(960(sigma-1)) and the displayed original physical geometry bounds, the fixed-family all-integer supremum is comparable to M_N^(2 sigma)/N. This includes and extends the previous sigma=3 family; it does not determine the fixed radical endpoint or valleys.'),
    ('BSPECTRAL_EDGE', ['B3.6'], ['/root/research_qedge_04'],
     ['Bspectral_edge_review/root_equation_v01.json','Bspectral_edge_review/source_adversarial_v01.json'],
     ['Bspectral_edge/physical_spectral_edge_v01.md'],
     'For the frozen cubic actual mixed metric and first physical output, q*=1, y is not in ran A^(3/2), and the inverse third spectral moment diverges. Every fixed positive logarithmic-depth window error tends to zero with logarithmic exponent zero; the displayed inverse-logarithmic subsequence bound holds.'),
    ('BSOURCE_LINEAR_RENEWAL', ['B3.3-paths','B3.4','B3.6'], ['/root/research_source_04'],
     ['Bsource_completion_review/root_linear_v01.json','Bsource_completion_review/qedge_adversarial_v01.json'],
     ['Bsource_completion/linear_renewal_v01.md'],
     'At every fixed interior floor-linear slope of positive actual pressure, all nonzero physical systems have bounded gaps between slots with the full positive exponential rate. This removes mixed rational entrance-zero exceptions. The local saddle-normalized block lower bound holds at every interior entrance zero.'),
    ('BSOURCE_SPARSE_DIVISORS', ['B3.3-paths','B3.4','B3.6'], ['/root/research_source_04'],
     ['Bsource_completion_review/root_sparse_v01.json','Bsource_completion_review/joint_sparse_adversarial_v01.json'],
     ['Bsource_completion/sparse_divisors_v01.md'],
     'Unbounded good finite inverse-divisor cutoffs Psi(Q)<=D Q^tau give true signed source divergent subsequences on every positive logarithmic path and beta<1/(tau+2). Every rank-one irrational rotation, including arbitrary Liouville angles and finite components, supplies tau=1, hence all beta<1/3. Sparse cutoffs do not give every-late-window assertions.'),
    ('BSOURCE_CRITICAL_SADDLE', ['B3.3-paths','B3.4','B3.6'], ['/root/research_source_04'],
     ['Bsource_completion_review/root_critical_v01.json','Bsource_completion_review/qedge_critical_adversarial_v01.json'],
     ['Bsource_completion/critical_saddle_v01.md'],
     'At critical pressure, true all-integer convergence is equivalent to the positive saddle-Hermite criterion J_T->0 at every analytic entrance order. Subexponential inverse divisors give all-slot success. Every rank-one irrational with p components gives critical success along T=pq_n+1. The exact analytic order is not claimed computable from unrestricted real inputs; unrestricted positive fluctuations are not classified.'),
    ('BJOINT_BOUNDARY_RESPONSE', ['B3.3-universal','B3.3-paths'], ['/root/research_joint_04'],
     ['Bjoint_stability_review/root_equation_v01.json','Bjoint_stability_review/qedge_adversarial_v01.json'],
     ['Bjoint_stability/imaginary_axis_drive_v01.md'],
     'For every fixed physical system and actual metric, the projected true boundary drive H_T/T and its v derivative vanish for |v|->infinity, |v|/T->0; the scalar response tends uniformly to zero at large boundary frequency. Each bounded-ratio annulus vanishes, and the signed central window extends to sqrt(L) g_L with g_L->infinity. An unbounded number of intermediate annuli remains open.'),
    ('BJOINT_TERMINAL_LAYER_MEANS', ['B3.3-universal','B3.3-paths'], ['/root/research_joint_04'],
     ['Bjoint_stability_review/root_terminal_layer_v01.json','Bjoint_stability_review/qedge_terminal_layer_v01.json'],
     ['Bjoint_stability/terminal_layer_means_v01.md'],
     'For every late terminal T, even on any sparse terminal subsequence, physical mean-square error across N<=L<=CN vanishes jointly as T,N->infinity. The assertion holds for every adaptively selected subset of at least delta_N N depths for one fixed-system delta_N down to zero. One prescribed exceptional depth at each terminal is still not excluded.'),
    ('BSOURCE_CRITICAL_LIOUVILLE', ['B3.3-paths','B3.4','B3.6'], ['/root/research_source_04'],
     ['Bsource_completion_review/joint_critical_witness_equation_v02.json','Bsource_completion_review/qedge_critical_witness_adversarial_v01.json'],
     ['Bsource_completion/critical_liouville_witness_v02.md'],
     'There exists one fixed actual nonconvolution Liouville AR(2) with a DC coordinate and rotating pair, one fixed metric and initial phase, whose source error at its own critical floor-linear slope has zero physical liminf and infinite limsup, including unbounded absolute DC-coordinate spikes. This is a nonconstructive existence theorem, not a classification of each prescribed Liouville system.'),
    ('BSOURCE_CRITICAL_ZERO_DC', ['B3.3-paths','B3.4','B3.6'], ['/root/research_source_04'],
     ['Bsource_completion_review/joint_zero_dc_equation_v01.json','Bsource_completion_review/qedge_zero_dc_adversarial_v01.json'],
     ['Bsource_completion/critical_zero_dc_v01.md'],
     'There exists one fixed actual nonconvolution two-output Liouville AR(2), with every physical output of zero Haar mean, whose source error at its own fixed critical slope has zero liminf and infinite limsup. Its signed physical entrance is nonzero. A separate true signed second-site dominance argument proves the lower bound; it is not inherited from a DC output.'),
    ('BSOURCE_ALL_SUBLINEAR_WEAK_METRIC', ['B3.3-paths','B3.4','B3.6'], ['/root/research_source_04'],
     ['Bsource_completion_review/root_weak_metric_equation_v01.json','Bsource_completion_review/qedge_weak_metric_adversarial_v01.json'],
     ['Bsource_completion/all_powers_weak_metric_v01.md'],
     'For every fixed Diophantine circle rotation there is g0(alpha)>0 such that every fixed actual G=g diag(2,1,1,1), 0<g<g0(alpha), and every fixed initial phase have true signed two-output source norm tending to infinity at every late slot whenever log T << L(T) << T. In particular this covers all fixed c>0 and 0<beta<1. The metric is fixed, the target is the stated physical rotating pair, and no all-metric or Liouville extension is asserted.'),
    ('BSOURCE_GENERIC_PHASE_ALL_POWERS', ['B3.3-paths','B3.4','B3.6'], ['/root/research_source_04'],
     ['Bsource_completion_review/root_generic_phase_equation_v01.json','Bsource_completion_review/qedge_generic_phase_adversarial_v01.json'],
     ['Bsource_completion/generic_phase_all_powers_v01.md'],
     'On any fixed connected finite-frequency orbit closure with actual SPD metric, nonzero physical output and subexponential inverse divisors, every fixed initial phase outside one proper real analytic zero set has all-slot source divergence on every log T << L(T) << T schedule. The same zero set works for all such paths. If the actual Gaussian Perron mean of the gauged physical mark is nonzero, there is no exceptional phase. Prescribed phases in the zero set and stronger Liouville arithmetic are not decided.'),
    ('BSOURCE_ARBITRARY_ARITHMETIC_GENERIC', ['B3.3-paths','B3.4','B3.6'], ['/root/research_source_04'],
     ['Bsource_completion_review/root_arbitrary_arithmetic_equation_v01.json','Bsource_completion_review/joint_arbitrary_arithmetic_adversarial_v01.json'],
     ['Bsource_completion/arbitrary_arithmetic_generic_v01.md'],
     'Without any inverse-divisor hypothesis, on any connected positive-dimensional compact finite-frequency closure with fixed actual SPD metric and nonzero physical output, each previously fixed positive logarithmic or sublinear-power schedule has limsup log norm/[L log(T/L)] = 1 for Haar-almost every fixed initial phase. The exceptional null set may depend on the prescribed path. A same-start two-slot maximum has rate one in Haar measure on genuine equal-depth pairs. No all-slot or every-initial-phase conclusion follows.'),
]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def collect_bindings(value, result):
    if isinstance(value, list):
        for item in value:
            collect_bindings(item, result)
    elif isinstance(value, dict):
        if isinstance(value.get('path'),str) and isinstance(value.get('sha256'),str):
            p=value['path']
            if p.startswith(('outputs/','plan/','tasks/')):
                result[p]=value['sha256']
        for k,v in value.items():
            if k.startswith(('outputs/','plan/','tasks/')) and isinstance(v,str) and len(v)==64:
                if k in result:
                    assert result[k]==v,k
                result[k]=v
            collect_bindings(v,result)


def register():
    path=WORK/'outputs/CLOSURE_LEDGER.json'
    ledger=json.loads(path.read_text())
    questions={q['id']:q for q in ledger['questions']}
    index=[]
    for name,parents,authors,reviews,manuscripts,scope in PACKETS:
        bound={};review_records=[];reviewers=[]
        for f in reviews:
            p=R/f;a=json.loads(p.read_text())
            reviewer=a.get('reviewer',a.get('reviewer_id'))
            assert reviewer and reviewer not in authors
            assert a.get('verdict',a.get('decision')) in ['PASS_SCOPED','PASS','ACCEPT_SUBTHEOREM']
            reviewers.append(reviewer)
            review_records.append({'path':str(p.relative_to(WORK)),'sha256':digest(p)})
            collect_bindings(a,bound)
        assert len(set(reviewers))==2
        for f in manuscripts:
            p=R/f;assert bound.get(str(p.relative_to(WORK)))==digest(p),f
        for f,h in bound.items():
            assert digest(WORK/f)==h,f
        result={'id':name,'parent_status':'PARTIAL','answers_original_contract':False,
                'scope_changed':False,'authors':authors,'reviewers':reviewers,
                'covered_questions':{p:questions[p]['question_sha256'] for p in parents},
                'accepted_scope':scope,'review_records':review_records,
                'reviewed_artifacts':bound,'all_bound_hashes_verified':True,
                'independent_implementations_replayed':name!='BJOINT_TERMINAL_LAYER_MEANS',
                'verification_notice':'Independent mathematical reviews establish only the scope above. Finite checks do not prove asymptotics; the terminal-layer corollary has an analytic proof with no new numerical certificate.'}
        dest=R/'integration'/f'{name}_ACCEPTANCE_v01.json'
        if dest.exists():
            assert json.loads(dest.read_text())==result,('Frozen acceptance changed',dest)
        else:
            dest.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
        rec={'path':str(dest.relative_to(WORK)),'sha256':digest(dest)}
        index.append({'id':name,'parents':parents,'scope':scope,'acceptance':rec,
                      'manuscripts':[str((R/f).relative_to(WORK)) for f in manuscripts]})
        for parent in parents:
            q=questions[parent];assert q['state']=='PARTIAL'
            accepted=q.setdefault('accepted_subresults',[])
            if rec not in accepted:
                assert all(e['path']!=rec['path'] for e in accepted)
                accepted.append(rec)
            for author in authors:
                if author not in q['author_ids']:q['author_ids'].append(author)
            for f,h in bound.items():
                if f.startswith('outputs/'):
                    old=q['required_artifacts'].get(f);assert old is None or old==h,f
                    q['required_artifacts'][f]=h
            q['required_artifacts'][rec['path']]=rec['sha256']
            oldreviews={e['path'] for e in q['review_records']}
            q['review_records'].extend(e for e in review_records if e['path'] not in oldreviews)
    path.write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
    (R/'integration/CHECKPOINT_04_ACCEPTED_RESULTS.json').write_text(json.dumps({
        'baseline_commit':'1ff13e825439f7e4a79a5dc6f920ba87da55a28a',
        'registered_parents':62,'accepted_parents':53,'new_parent_closures':0,
        'accepted_packets':index,'research_complete':False},ensure_ascii=False,indent=2)+'\n')
    print('Registered',len(index),'double-reviewed scoped packets; all original parent states preserved.')


if __name__=='__main__':
    register()
