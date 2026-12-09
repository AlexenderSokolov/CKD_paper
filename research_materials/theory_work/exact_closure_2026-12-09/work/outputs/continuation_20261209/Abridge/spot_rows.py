"""Compare the new fixed-point mass engine with the older outward MPFI u recurrence."""
from fractions import Fraction as Q
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from compact import S, partition

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"Aexp"))
import certify

spec=importlib.util.spec_from_file_location("grids",HERE.parent/"Aexp_review"/"endpoints.py")
grids=importlib.util.module_from_spec(spec)
spec.loader.exec_module(grids)


def run():
    vals=[]
    cells=partition()
    with tempfile.TemporaryDirectory(dir=HERE) as td:
        tempfile.tempdir=td
        binpath=Path(td)/"mesh"
        subprocess.run(["cc","-std=c11","-O3",str(HERE/"mesh_prefix.c"),"-lgmp","-o",str(binpath)],check=True)
        for index in (0,19,41,65,82):
            _,l,r,first,last,_=cells[index]
            x=(l+r)*S//2
            lam=Q(x,S)
            z=grids.box(lam)
            z2=grids.times(z,z)
            C=grids.times(grids.box(Q(2,5)),grids.times(grids.LN,grids.times(grids.plus(grids.ONE,z2),
                         grids.inverse(grids.plus(grids.ONE,z)))))
            masses=list(map(int,subprocess.run([binpath],input=f"{x} {first} {last}\n",text=True,
                            capture_output=True,check=True).stdout.split()))
            us=certify.rows([(lam,lam,n,160,0) for n in range(first,last+1)])
            for n,b,u in zip(range(first,last+1),masses,us,strict=True):
                qs=grids.box(lam**(2*(n-1)))
                exponent=grids.times(C,grids.plus(grids.ONE,grids.times(grids.box(Q(1,2)),
                                      grids.times(grids.minus(z,grids.ONE),qs))))
                attenuation=grids.minus_exp(exponent)
                weighted=grids.times(grids.box(*u),attenuation)
                if n%2==0: weighted=grids.minus(grids.ZERO,weighted)
                lower,upper=(Q(t,grids.D) for t in weighted)
                mesh=Q(b,S)
                dev=max(abs(lower-mesh),abs(upper-mesh))
                assert dev<Q(3,10**49)
                vals.append(dict(cell=index,n=n,mpfi_b_e50=grids.rounded((lower,upper),50),
                                 absolute_difference_up_e65=-(-dev*10**65//1)))
        # The older prefix loader retains its own nested temporary directory.
        certify.get_binary.folder.cleanup()
    print(json.dumps(dict(mass_comparisons=len(vals),results=vals),indent=2))


if __name__=="__main__":
    run()
