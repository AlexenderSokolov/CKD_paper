"""Outward rational checks on the elementary inequalities and a separate audit of the pole."""
from fractions import Fraction as Q
from math import isqrt
import json
import high_line_independent as line

def expbox(x):
    x=Q(x)
    if x<0:
        low,up=expbox(-x);return 1/up,1/low
    a=Q(1); total=a;k=0
    while True:
        k+=1; a*=x/k; total+=a
        if k>2*x and a<Q(1,10**50):
            return total,total+2*a*x/(k+1)
def E(x):return expbox(x)[1]
def e(x):return expbox(x)[0]
def sqrtup(x):
    s=10**16;return Q(isqrt(x*s*s//1)+1,s)
def cos_bounds(t):
    term=Q(1); v=term
    for j in range(1,15):
        term*=-t*t/(2*j*(2*j-1));v+=term
    return v+term*(-t*t)/(30*29),v
def go():
    ln2lo=Q('.69314718055994');ln2up=Q('.69314718055995')
    assert E(ln2lo)<2<e(ln2up)
    assert e('.012')>Q('1.012') and e('.052')>Q('1.0527')
    for hh,llo,alo,ahi,bl,bh,decay,loss,pre,full in [
        ('.012','1.966','.544','.56','0','.278','2.39','1.4','1.51','3.10'),
        ('.052','1.888','.52','.59','.245','.29','1.94','1.46','1.71','3.83')]:
        H,eta_low,Alo,Ahi,betalo,betahi,dec,lost,pr,ft=map(Q,(hh,llo,alo,ahi,bl,bh,decay,loss,pre,full))
        B2=Q('5.29'); eta_up=Q('1.99')
        a_lo=4*ln2lo/5;a_hi=2*ln2up*(1+E(2*H))/5
        assert eta_low<eta_up*e(-H)
        assert Alo<a_lo*eta_low/2 and a_hi*eta_up/2<Ahi
        assert betalo<a_lo*(eta_low-1)/2 and a_hi*(eta_up-1)/2<betahi
        assert 16*(1-(Q(22,7)**2)/12)>sqrtup(4*Q(22,7)*Ahi)
        assert 4/(Alo*B2)<lost and Q('.9')*Alo*(eta_low-1)**2*B2>dec
        assert 8*10*E(-(dec-lost)/H)<1
        assert betahi*B2*E(2*H)<pr
        assert Q(810)/H**2<e((ft-pr-lost)/H)
        assert (1+E(H))**2+E(2*H)<100*(2*ln2lo/5)
        if H==Q('.012'):
            assert Q('.743')**2<a_lo and a_hi<Q('.751')**2
            assert Q('2.036')>Q('2.4')-2*Q('.245')*Q('.743')
            assert Q('3.14')-Q('.24')*Q('4.2')**2+Q('2.036')*Q('4.2')*sqrtup(H)<-Q('.15')
            assert (E(H)-1)*(Q('4.2')/Q('.10954')+Q('.751'))<Q('.473')
            assert Q('.10954')**2<H
            assert Q('1.037')+Q('2.8')*(2*Q('.473')*Q('6.7')/Q('3.14')+Q('.0001'))<Q('6.7')
            assert Q('7.7')*(E(H)-1)*Q('6.7')<Q('.63')
            assert Q('1.99')/Q('2.0')<1
        else:
            assert E((ft-Q('.245')*36)/H)<Q(3,10**42)
    k=Q('3.25'); z=Q('7.41'); zlow=Q('7.4')
    assert Q('4.6')**2>2*k*k and zlow**2==Q('2.4')**2+49<z*z
    eps=1/zlow**2+3/zlow**4+15*z/k**7
    assert eps<Q('.052') and (1/zlow+3/zlow**3+15*z*z/k**7)/(1-eps)<Q('.4')
    b=Q('.464')
    assert Q('.79')/Q('.948')*(Q('.61')/b+3/(7*b*b)+Q('2.7')/(49*b**3))<Q('3.4')
    assert Q('1.936')*Q('.751')>0 and Q('3.38')*e(-Q('1.936')*Q('.751'))/Q('.751')>Q('1.04')
    assert cos_bounds(Q('.4')*Q('2.796'))[1]<Q('.44')
    assert Q('.565')*Q('2.796')>Q(11,7)
    assert E(Q('1.936')*Q('.4'))<Q('2.18') and E(Q('1.936')*Q('.565'))<3
    assert Q('2.18')*Q('.4')**2/2+3*Q('.44')*(Q('.565')**2-Q('.4')**2)/2<Q('.281')
    assert (1-Q('.281'))*Q('1.04')>Q('.74')
    x=Q('.928'); ar=Q('.751')
    assert Q('3.43')**2*(2/x**3+2*ar/x**2+ar*ar/x)<Q('7.7')**2
    wc=line.weights(-Q('1.916'))
    fc=line.boole(Q('2.816')*line.FREQ,wc,wc)[0]
    upper=line.q_mod(fc)+Q(4,100000)
    assert upper<Q('.0005')
    assert (Q('.0005')+Q('.02'))*E('.08')<Q('.023')
    assert Q('.0005')+Q('.002')*Q('.02')+Q('2.2')*Q('.02')**2<Q('.02')
    assert Q('1.0758')**10>1+Q('1.0758')
    print(json.dumps({'small_h_rational_checks':'pass','compact_rational_checks':'pass','large_frequency_and_pole_checks':'pass','pole_center_modulus_ceiling_e9':-(-upper*10**9//1),'mu9_below_last_rational_endpoint':True},indent=2))
if __name__=='__main__':go()
