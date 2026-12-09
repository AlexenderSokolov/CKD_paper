/* Outward real interval evaluation of the original normalized recurrence.
   Build on Debian-like Linux with libmpfi, libmpfr, libgmp installed.
   Prefer the distribution header when the development package is present. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <gmp.h>
#if __has_include(<mpfi.h>)
#include <mpfi.h>
#else
/* The public MPFR 4.x and MPFI 1.5.x types and functions used here.
   Some execution images provide the runtime libraries and omit dev headers. */
typedef long mpfr_prec_t;
typedef struct { long _mpfr_prec; int _mpfr_sign; long _mpfr_exp; mp_limb_t *_mpfr_d; } __mpfr_struct;
typedef __mpfr_struct mpfr_t[1];
typedef enum { MPFR_RNDN, MPFR_RNDZ, MPFR_RNDU, MPFR_RNDD } mpfr_rnd_t;
typedef struct { __mpfr_struct left, right; } __mpfi_struct;
typedef __mpfi_struct mpfi_t[1];
extern void mpfi_init2(mpfi_t,mpfr_prec_t),mpfi_clear(mpfi_t),mpfr_init2(mpfr_t,mpfr_prec_t),mpfr_clear(mpfr_t);
extern int mpfi_set_ui(mpfi_t,unsigned long),mpfi_set(mpfi_t,const mpfi_t),mpfi_const_log2(mpfi_t);
extern int mpfi_add(mpfi_t,const mpfi_t,const mpfi_t),mpfi_sub(mpfi_t,const mpfi_t,const mpfi_t),mpfi_mul(mpfi_t,const mpfi_t,const mpfi_t),mpfi_div(mpfi_t,const mpfi_t,const mpfi_t);
extern int mpfi_add_ui(mpfi_t,const mpfi_t,unsigned long),mpfi_sub_ui(mpfi_t,const mpfi_t,unsigned long),mpfi_mul_ui(mpfi_t,const mpfi_t,unsigned long),mpfi_div_ui(mpfi_t,const mpfi_t,unsigned long);
extern int mpfi_sqr(mpfi_t,const mpfi_t),mpfi_exp(mpfi_t,const mpfi_t),mpfi_neg(mpfi_t,const mpfi_t),mpfi_interv_q(mpfi_t,const mpq_t,const mpq_t);
extern int mpfi_get_left(mpfr_t,const mpfi_t),mpfi_get_right(mpfr_t,const mpfi_t),mpfr_mul_z(mpfr_t,const mpfr_t,const mpz_t,mpfr_rnd_t),mpfr_get_z(mpz_t,const mpfr_t,mpfr_rnd_t);
#endif

static void output(const mpfi_t v, const mpz_t scale, int bits) {
    mpfr_t x;
    mpz_t lo, hi;
    mpfr_init2(x,bits);
    mpz_inits(lo,hi,NULL);
    mpfi_get_left(x,v);
    mpfr_mul_z(x,x,scale,MPFR_RNDD);
    mpfr_get_z(lo,x,MPFR_RNDD);
    mpfi_get_right(x,v);
    mpfr_mul_z(x,x,scale,MPFR_RNDU);
    mpfr_get_z(hi,x,MPFR_RNDU);
    gmp_printf(" %Zd %Zd",lo,hi);
    mpz_clears(lo,hi,NULL);
    mpfr_clear(x);
}

static void run(const char *l, const char *r, int T,int digits,int trace) {
    const int bits=4*digits+96;
    mpfi_t lam,c,f,xx,e,b,k,one,xi,delta,v,prev,gap;
    mpfi_t *q=calloc(T+1,sizeof(mpfi_t)), *u=calloc(T+1,sizeof(mpfi_t));
    if(!q || !u) exit(2);
    mpfi_t *temps[]={&lam,&c,&f,&xx,&e,&b,&k,&one,&xi,&delta,&v,&prev,&gap};
    size_t n=sizeof(temps)/sizeof(*temps);
    for(size_t j=0;j<n;j++) mpfi_init2(*temps[j],bits);
    for(int j=0;j<=T;j++) { mpfi_init2(q[j],bits); mpfi_init2(u[j],bits); }
    mpq_t left,right;
    mpq_inits(left,right,NULL);
    if(mpq_set_str(left,l,10)||mpq_set_str(right,r,10)) exit(3);
    mpq_canonicalize(left);mpq_canonicalize(right);
    if(mpq_cmp(left,right)>0 || mpq_cmp_ui(left,1,1)<=0) exit(4);
    mpfi_interv_q(lam,left,right);
    mpz_t scale;
    mpz_init(scale);mpz_ui_pow_ui(scale,10,digits);
    mpfi_set_ui(one,1);
    mpfi_sqr(f,lam);mpfi_add_ui(f,f,1);
    mpfi_const_log2(c);mpfi_mul(c,c,f);mpfi_mul_ui(c,c,2);
    mpfi_div_ui(c,c,5);mpfi_add_ui(b,lam,1);mpfi_div(c,c,b);
    /* q[0]=1 is the first physical row. */
    mpfi_set_ui(q[0],1);mpfi_sqr(u[0],lam);
    mpfi_sub_ui(b,lam,1);mpfi_mul(xi,c,b);mpfi_mul(xi,xi,lam);
    mpfi_sqr(delta,lam);mpfi_sub_ui(delta,delta,1);mpfi_mul(delta,delta,b);mpfi_mul(delta,delta,c);
    for(int j=1;j<T;j++) mpfi_mul(q[j],q[j-1],lam);
    for(int t=0;t<T;t++) {
        if(t>0) {
            mpfi_sqr(xx,q[t]);mpfi_sub_ui(xx,xx,1);mpfi_mul(xx,xx,c);
            mpfi_neg(xx,xx);mpfi_exp(e,xx);mpfi_mul(f,e,q[t]);mpfi_mul(f,f,u[0]);
            if(t%2) mpfi_neg(f,f);
            mpfi_add(u[t],u[t-1],f);
            for(int s=0;s<=t-2;s++) {
                mpfi_sub(xx,q[t],q[s]);mpfi_sub(b,q[t],q[s+1]);mpfi_mul(xx,xx,b);
                mpfi_mul(xx,xx,c);mpfi_neg(xx,xx);mpfi_exp(e,xx);mpfi_mul(k,e,u[s]);
                if((t-s)%2) mpfi_add(u[t],u[t],k); else mpfi_sub(u[t],u[t],k);
            }
        }
        if(trace) {
            mpfi_sqr(xx,q[t]);mpfi_sub_ui(b,xx,1);mpfi_mul(b,b,xi);
            mpfi_exp(e,b);mpfi_mul(v,e,u[t]);output(v,scale,bits);
            if(t==T-1) {
                mpfi_mul(b,delta,xx); mpfi_neg(b,b);mpfi_exp(e,b);
                mpfi_mul(b,e,prev);mpfi_sub(gap,v,b);output(gap,scale,bits);
            }
            mpfi_set(prev,v);
        }
    }
    if(!trace) output(u[T-1],scale,bits);
    puts("");fflush(stdout);
    for(int j=0;j<=T;j++){mpfi_clear(q[j]);mpfi_clear(u[j]);}
    free(q);free(u);
    for(size_t j=0;j<n;j++) mpfi_clear(*temps[j]);
    mpz_clear(scale);mpq_clears(left,right,NULL);
}

int main(void) {
    char l[16384],r[16384];int T,d,tr;
    while(scanf("%16383s %16383s %d %d %d",l,r,&T,&d,&tr)==5) {
        if(T<2 || T>10000 || d<8 || d>9000 || (tr!=0 && tr!=1))return 1;
        run(l,r,T,d,tr);
    }
    return ferror(stdin)!=0;
}
