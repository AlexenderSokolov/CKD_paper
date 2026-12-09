/* Independent 256-bit real Gaussian solve for the compact witness cover.
   Physical exponents split at 8, 24, 40 fractional bits. Initialization
   receives four exact floor constants computed independently in Python.
   All Gaussian arguments >=144 are discarded. No project headers. */
#include <gmp.h>
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <assert.h>

#if GMP_NUMB_BITS != 64
#error "verified implementation requires 64-bit GMP limbs"
#endif

#define SLOTS 410
static mpz_t scale, e8[144*256], e24[65536], e40[65536];
static mpz_t tmp_x,resid,poly,term,l2,rv;
static void mfix(mpz_t ans, const mpz_t x,const mpz_t y) {
    mpz_mul(ans,x,y);
    mpz_fdiv_q_2exp(ans,ans,256);
}
static void table(mpz_t *tab, int n) {
    mpz_t base;
    mpz_init(base); assert(gmp_scanf("%Zd",base)==1);
    mpz_init_set(tab[0],scale);
    for(int i=1;i<n;i++) {
        mpz_init(tab[i]); mfix(tab[i],tab[i-1],base);
    }
    mpz_clear(base);
}
static void gaussian(mpz_t ans, const mpz_t arg) {
    assert(mpz_sgn(arg)>=0 && mpz_size(arg)<=5);
    unsigned long whole=mpz_getlimbn(arg,4);
    if(whole>=144) {mpz_set_ui(ans,0); return;}
    uint64_t top=mpz_getlimbn(arg,3);
    unsigned j=(unsigned)(whole*256+(top>>56));
    mfix(tmp_x,e8[j],e24[(top>>40)&65535]);
    mfix(tmp_x,tmp_x,e40[(top>>24)&65535]);
    mpz_fdiv_r_2exp(resid,arg,216);
    /* positive fixed grid Taylor coefficients for 1-y+y^2/2-y^3/6+y^4/24 */
    mpz_sub(poly,scale,resid); mfix(term,resid,resid);
    mpz_fdiv_q_2exp(rv,term,1); mpz_add(poly,poly,rv);
    mfix(term,term,resid); mpz_fdiv_q_ui(rv,term,6); mpz_sub(poly,poly,rv);
    mfix(term,term,resid); mpz_fdiv_q_ui(rv,term,24); mpz_add(poly,poly,rv);
    mfix(ans,poly,tmp_x);
}
int main(void) {
    mpz_inits(scale,tmp_x,resid,poly,term,l2,rv,NULL);
    mpz_set_ui(scale,1); mpz_mul_2exp(scale,scale,256);
    assert(gmp_scanf("%Zd",l2)==1);
    table(e8,144*256); table(e24,65536); table(e40,65536);
    mpz_t lam,lsq,shape,power[SLOTS],b[SLOTS],x,w,summand,cap;
    mpz_inits(lam,lsq,shape,x,w,summand,cap,NULL);
    mpz_mul_ui(cap,scale,10);
    for(int j=0;j<SLOTS;j++) mpz_inits(power[j],b[j],NULL);
    int first;
    while(gmp_scanf("%Zd %d",lam,&first)==2) {
        assert(first>=1 && first+1<=SLOTS);
        mpz_set(power[0],scale);
        mfix(lsq,lam,lam); mpz_add(shape,lsq,scale);
        mfix(shape,shape,l2); mpz_fdiv_q_ui(shape,shape,5);
        for(int i=1;i<=first;i++) mfix(power[i],power[i-1],lam);
        assert(mpz_cmp_ui(power[first],0)>0 && mpz_getlimbn(power[first],4)<120);
        for(int i=0;i<=first;i++) {
            mfix(x,power[i],power[i]); mfix(x,x,shape); gaussian(w,x);
            mfix(x,power[i],lsq); mfix(b[i],w,x);
            for(int j=0;j<i;j++){
                mpz_sub(x,power[i],power[j]); mfix(x,x,x); mfix(x,x,shape);
                gaussian(w,x);mfix(summand,b[j],w);
                mpz_sub(b[i],b[i],summand);
            }
            assert(mpz_cmpabs(b[i],cap)<0);
        }
        gmp_printf("%Zd %Zd\n",b[first-1],b[first]);
    }
    return ferror(stdin)!=0;
}
