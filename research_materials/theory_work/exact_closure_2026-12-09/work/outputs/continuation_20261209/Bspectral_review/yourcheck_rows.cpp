// Full 192-by-192 source and query grids, with no cardinal interpolation.
// For each query the two phase-plane exponent contributions factor by source coordinate.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <limits>
#include <vector>
using Int = std::int64_t;
using Wide = __int128_t;
constexpr int n=192, count=n*n;
constexpr Int unit=Int(1)<<61;
using V = std::vector<Int>;
V read(std::ifstream &in, int size){V x(size); in.read(reinterpret_cast<char*>(x.data()),size*sizeof(Int)); assert(in);return x;}
void write(std::ofstream &out,const V& x){out.write(reinterpret_cast<const char*>(x.data()),x.size()*sizeof(Int));assert(out);}
Int fix(Wide a){return static_cast<Int>(a/unit);}
Int mul(Int a,Int b){return fix(Wide(a)*b);}
int main(int argc,char**argv){
  assert(argc==4);
  std::ifstream tables(argv[1],std::ios::binary),candidate(argv[2],std::ios::binary);
  auto own=read(tables,n),diff=read(tables,n),sum=read(tables,n),b=read(tables,count);
  read(candidate,count);auto g=read(candidate,count);
  for(const auto &t:{own,diff,sum})for(auto x:t) assert(0<=x && x<=unit);
  V bg(count),den(count),num(count);
  for(int s=0;s<count;s++){
    assert(b[s]>=0 && Wide(192)*b[s]<16*Wide(unit));
    assert(-unit<g[s] && g[s]<unit);
    bg[s]=mul(b[s],g[s]);
  }
  // Every absolute partial sum below is <16*u^{-2}=2^126, without cancellation.
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){
    std::array<Int,n> v{},u{};
    for(int s=0;s<n;s++){
      u[s]=mul(mul(own[(i-s+n)%n],diff[(j-s+n)%n]),sum[(j+s)%n]);
      v[s]=mul(mul(own[(j-s+n)%n],diff[(i-s+n)%n]),sum[(i+s)%n]);
    }
    Wide d=0,z=0;
    for(int a=0;a<n;a++){
      Wide inner_d=0,inner_z=0;
      for(int s=0;s<n;s++){
        inner_d+=Wide(v[s])*b[a*n+s];inner_z+=Wide(v[s])*bg[a*n+s];
      }
      d+=Wide(u[a])*(inner_d/(n*Wide(unit)));
      z+=Wide(u[a])*(inner_z/(n*Wide(unit)));
    }
    den[i*n+j]=Int(d/(n*Wide(unit)));num[i*n+j]=Int(z/(n*Wide(unit)));
  }
  std::ofstream out(argv[3],std::ios::binary);write(out,den);write(out,num);
}
