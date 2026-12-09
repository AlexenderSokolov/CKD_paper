from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from runpy import run_path

path = Path("outputs/checks/A3_near_one_certificate.py")
assert sha256(path.read_bytes()).hexdigest() == "d2a0db800b48a80c6a212bcdac36bb213976dfbbd6b87e0ecf572b8db8ede573"
lib = run_path(str(path))
base = lib["base"]

SPEC = (
    "1.085", 70, 400,
    [
        ("1.08506","1.0870",1),("1.0870","1.0875",-2),("1.0875","1.0897",-1),
        ("1.0897","1.0902",2),("1.0902","1.0926",1),("1.0926","1.0931",-2),
        ("1.0931","1.0958",-1),("1.0958","1.0963",2),("1.0963","1.0970",1),
    ],
    [
        ("1.0872224889","1.0872224893",-1,34,-1,16,"19/20","2e-8","1e-11"),
        ("1.0899364825","1.0899364830",1,32,1,16,"19/20","1e-7","6e-11"),
        ("1.0928557063","1.0928557069",-1,31,-1,16,"19/20","1e-7","4e-11"),
        ("1.0960059430","1.0960059436",1,33,1,16,"19/20","5e-10","1e-15"),
    ],
    ("1.085070245491","1.085070245492",1),
)

def verify_second_slots():
    lib["second_slots"].__globals__["SPEC"] = SPEC
    lib["second_slots"]()

if __name__ == "__main__":
    base["verify_question"]()
    base["verify_band"](8,SPEC)
    verify_second_slots()
