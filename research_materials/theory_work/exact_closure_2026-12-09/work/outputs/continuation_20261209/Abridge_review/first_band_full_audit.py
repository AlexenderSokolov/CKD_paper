"""Independent first band and seams. Finite calculations use the reviewer's
own GMP maximal-chain engine and the Chebyshev-zero proof of legacy_primary_independent.py."""
from legacy_primary_independent import *
import hashlib

def main():
    a=HERE.parent/'Abridge'; mpath=a/'FULL_FREEZE.json'; m=json.loads(mpath.read_text())
    H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    assert H(mpath)=='679e0aa2363b535e0a05c8d2a7374ac0af323c45496e0b1fb6072199bd681102'
    for f,h in m['sha256'].items():assert H(WORK/f)==h
    assert len(m['sha256'])==134 and len(m['local_review_provenance'])==22
    for x in m['coverage_and_dependencies']:
        for f in x['source_and_certificate_paths']+x['local_review_paths']:assert f in m['sha256']
    for f,rec in m['local_review_provenance'].items():
        assert rec['review_note_path'] in m['sha256'] and f in m['sha256']
        for name in rec['independent_computational_artifacts']:assert name in m['sha256']
    for d in m['source_tie_polynomial_brackets_rechecked']:
        j,l,r=d['j'],Q(d['strict_lower']),Q(d['strict_upper'])
        assert l**(j+1)<l+1 and r**(j+1)>r+1
    reg=json.loads((WORK/'plan/04_QUESTION_REGISTER.json').read_text())
    q=next(x for x in reg['questions'] if x['id']=='A3.4')
    assert hashlib.sha256(json.dumps(q,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==m['question_sha256']
    assert '/root/review_abridge_adversarial' not in m['author_ids']
    tests=[]
    with TemporaryDirectory(dir=HERE) as tmp:
        exe=Path(tmp)/'prefix'
        subprocess.run(['cc','-std=c11','-Wall','-O3',str(HERE/'primary_prefix.c'),'-lgmp','-o',str(exe)],check=True)
        for l,r,g,T,p,target in [('1.60','1.70',-1,6,32,'0'),('1.70','1.80',2,6,80,'1.99'),('1.80','1.99',1,6,32,'0'),('1.418','1.42',1,9,30,'.069')]:
            lo,hi=Q(l),Q(r);d,M=bounds_domain(lo,hi,T);e,e1=tail(lo,T,p,M,d)
            n,P,v,v1=interpolate(exe,lo,hi,T)
            if g==2: poly=derivative(P[0]); test=(hi-lo)*(v1+e1+Q(target))/2
            else: poly=P[0];test=v+e+Q(target)
            leaves,extra=certsign(poly,test,1 if g>0 else -1)
            tests.append(dict(l=l,r=r,quantity='derivative' if g==2 else 'value',goal=g,threshold=target,full_leaves=leaves,nodes=n,excess_floor_e12=extra*10**12//1))
        for x,sgn in [('1.743',-1),('1.744',1)]:
            l=Q(x);d,M=bounds_domain(l,l,6); e,_=tail(l,6,80,M,d)
            u=prefix(exe,[l*S//1],6)[0][-1]
            assert sgn*Q(u,S)>e+Q(1,10**33)
        # Distinct finite-slot event. Since u_2=-exp(-S_2)r_2,
        # these signs also bound the actual physical zero.
        for x,sgn in [('1.418',-1),('1.42',1)]:
            u=prefix(exe,[Q(x)*S//1],2)[0][-1]
            assert sgn*Q(u,S)>Q(1,10**33)
    L=Q('1.99')
    assert 2*(1+L*L)*(L-1)/5>Q(7,4) and 2*(1+L*L)*L*(L-1)**2/5>3
    assert 2**7*3**4>10**4 and L*L>3
    assert Q(2,5)-Q(1,25)-Q(26,25)*Q(8,49)/(1-Q(8,49))==Q(161,1025)
    print(json.dumps(dict(frozen_files=134,local_receipts=22,scope_groups=len(m['coverage_and_dependencies']),polynomial_tie_brackets=13,first_band=tests,root_1743_1744='opposite primary signs',finite_slot_1418_1420='opposite r2 signs',large_parameter_lower='161/1025'),indent=2))
if __name__=='__main__':main()
