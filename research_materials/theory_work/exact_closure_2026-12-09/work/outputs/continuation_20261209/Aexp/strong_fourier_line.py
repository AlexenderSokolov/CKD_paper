"""Rational finite certificate for the half-Gaussian Fourier multiplier."""
from fractions import Fraction as Q
from continuum_pole import atan_box, cadd, cmul,cscale

def norm1(z):return abs(z[0])+abs(z[1])

def run():
    a,b=atan_box(Q(1,5)),atan_box(Q(1,239))
    low,hi=Q("1.25331413731549"),Q("1.25331413731551")
    assert low**2<(16*a[0]-4*b[1])/2<(16*a[1]-4*b[0])/2<hi**2
    # Use exact rational Taylor coefficients once per node. The contribution
    # from initial F(0) uncertainty is (F(0)-low) exp(z²/2), bounded by e³<21.
    for j in range(7*64+1):
        z=(-Q(11,5),Q(j,64))
        z2=cmul(z,z)
        even,odd=(low,Q(0)),cscale(-1,z)
        total=cadd(even,odd)
        for k in range(2,222,2):
            even=cscale(Q(1,k),cmul(even,z2))
            odd=cscale(Q(1,k+1),cmul(odd,z2))
            total=cadd(total,cadd(even,odd))
        assert z[0]**2+z[1]**2<54
        # Subsequent ratios <1/4 for both parity tails.
        err=(norm1(even)+norm1(odd))/3+21*(hi-low)
        prod=cmul(z,total)
        # For |w-z|<=1/64, |w|<8, e^(8/64)<8/7.
        # The actual |F(z)| upper bound is norm1(total)+err.
        # |(w F(w))'| <= 65 |F(w)|+8 on the disk, sharpened using
        # a local rational modulus upper bound from component squares.
        radius=Q(1,128)
        ub=next(Q(k,16) for k in range(1,129) if Q(k,16)**2>=z[0]**2+z[1]**2)+radius
        Fmax=Q(8,7)*(norm1(total)+err+radius)
        var=radius*((1+ub*ub)*Fmax+ub)
        bound=max(abs(prod[0]),abs(prod[1]))-8*err-var
        assert prod[0]**2+prod[1]**2>(Q(3,4)+8*err+var)**2,(j,float(bound))
    print("449 closed disks and the rotated contour give |sF(s)|>3/4 throughout Re(s)=-11/5.")
if __name__=="__main__":run()
