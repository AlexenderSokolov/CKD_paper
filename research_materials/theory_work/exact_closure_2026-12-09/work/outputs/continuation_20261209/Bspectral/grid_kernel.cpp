// Deterministic fixed-point implementation. Every dot is a checked 128-bit integer sum.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>
#include <vector>
using I = std::int64_t;
using H = __int128_t;
using Vec = std::vector<I>;
constexpr I F = I(1) << 61;
constexpr int N = 192, C = 53, P = C*C;
constexpr H LIMIT = (H(1) << 126);
I checked(H x) {
    assert(x >= -H(std::numeric_limits<I>::max()) && x <= H(std::numeric_limits<I>::max()));
    return I(x);
}
I fixed(H x, H divisor=F) {return checked(x/divisor);} // toward zero, absolute error <1 tick
H maximum(const Vec &v) {
    H m=0;
    for (I a:v) m=std::max(m,H(std::abs(a)));
    return m;
}
void read(std::istream& f, Vec &v) {
    f.read(reinterpret_cast<char*>(v.data()),v.size()*sizeof(I));
    assert(f.good());
}
void write(std::ostream& f, const Vec &v) {
    f.write(reinterpret_cast<const char*>(v.data()),v.size()*sizeof(I));
    assert(f.good());
}

struct Grid {
    Vec b=Vec(N*C), bt=Vec(C*N), ker=Vec(P*P), weight=Vec(N*N);
    H rowb=0,colb=0,rowk=0;
    explicit Grid(std::istream& in) {
        read(in,b);
        Vec fac(3*C);
        read(in,fac);
        read(in,weight);
        for(int i=0;i<N;++i) {
            H s=0;
            for(int j=0;j<C;++j) {bt[j*N+i]=b[i*C+j]; s+=std::abs(b[i*C+j]);}
            rowb=std::max(rowb,s);
        }
        for(int j=0;j<C;++j) {
            H s=0;
            for(int i=0;i<N;++i) s+=std::abs(bt[j*N+i]);
            colb=std::max(colb,s);
        }
        for(int i=0;i<C;++i) for(int j=0;j<C;++j) {
            I *row=&ker[(i*C+j)*P];
            H s=0;
            for(int a=0;a<C;++a) for(int t=0;t<C;++t) {
                I h=fac[(i-a+C)%C];
                h=fixed(H(h)*fac[(j-t+C)%C]);
                h=fixed(H(h)*fac[C+(i-t+C)%C]);
                h=fixed(H(h)*fac[C+(j-a+C)%C]);
                h=fixed(H(h)*fac[2*C+(i+t)%C]);
                h=fixed(H(h)*fac[2*C+(j+a)%C]);
                assert(h>=0 && h<=F);
                row[a*C+t]=h; s+=h;
            }
            rowk=std::max(rowk,s);
        }
        // Integer ceilings in units of 1/1000 suffice for the outer proof.
        auto ceilpermil=[](H v,H den) {return checked((1000*v+den-1)/den);};
        std::cout << "matrix " << ceilpermil(rowb,F) << " "
                  << ceilpermil(colb*C,F*H(N)) << " " << ceilpermil(rowk,F*H(P)) << "\n";
    }
    Vec transform(const Vec &in,int rows,int cols, bool transpose, bool first) const {
        // Applies a one-dimensional factor on axis zero or one.
        const Vec &mat=transpose?bt:b;
        int nr=transpose?C:N, nc=transpose?N:C;
        int outrows= first?nr:rows, outcols=first?cols:nr;
        assert((first?rows:cols)==nc);
        assert(maximum(in)<LIMIT/(transpose?colb:rowb));
        Vec out(outrows*outcols);
        for(int i=0;i<outrows;++i) for(int j=0;j<outcols;++j) {
            int r=first?i:j;
            const I *coef=&mat[r*nc], *v=first?&in[j]:&in[i*cols];
            int stride=first?cols:1;
            H t=0;
            for(int k=0;k<nc;++k) t+=H(coef[k])*v[k*stride];
            // Source transforms use C/N; avoid multiplying a full dot by C first.
            if(transpose) out[i*outcols+j]=fixed(H(fixed(t))*C,N);
            else out[i*outcols+j]=fixed(t);
        }
        return out;
    }
    Vec numerator(const Vec& g) const {
        Vec v(N*N);
        for(int k=0;k<N*N;++k) v[k]=fixed(H(weight[k])*g[k]);
        v=transform(v,N,N,true,false);
        v=transform(v,N,C,true,true);
        assert(maximum(v)<LIMIT/rowk);
        Vec z(P);
        for(int i=0;i<P;++i) {
            const I *k=&ker[i*P];
            H s=0;
            for(int j=0;j<P;++j) s+=H(k[j])*v[j];
            z[i]=fixed(s,H(F)*P);
        }
        z=transform(z,C,C,false,false);
        return transform(z,C,N,false,true);
    }
};
int main(int argc,char** argv) {
    assert(argc==4);
    std::ifstream in(argv[1],std::ios::binary);
    std::ofstream out(argv[2],std::ios::binary);
    std::ofstream path(argv[3],std::ios::binary);
    Grid grid(in);
    Vec y(N);
    read(in,y);
    Vec g(N*N,F), den=grid.numerator(g);
    assert(*std::min_element(den.begin(),den.end())>0);
    write(out,den);
    for(int i=0;i<N*N;++i) g[i]=y[i/N];
    for(int j=0;j<=96;++j) {
        write(path,g);
        auto num=grid.numerator(g);
        std::cout << "step " << j << " " << checked(maximum(g)) << "\n";
        if(j==96) write(out,g);
        for(int i=0;i<N*N;++i) {
            I ag=fixed(H(num[i])*F,den[i]);
            g[i] = j==96?ag:checked(H(g[i])-ag);
        }
    }
    write(out,g);
}
