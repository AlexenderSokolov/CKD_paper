/* Fixed binary grid for real, physical Gaussian rows. Input is an exact
   lambda numerator in units 2^-256, followed by first and last output slot.
   See compact_v1.md for the a posteriori enclosure on all printed values. */
#include <gmp.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#if GMP_NUMB_BITS != 64
#error This fixed-grid limb extractor requires 64-bit GMP number limbs.
#endif

enum { BITS=256, MAXROW=410, TABLE=65536 };
static mpz_t one, logtwo, exp_lut[4][TABLE], rsmall, r2, r3, poly, scratch;
static const char *bases[]={
 "5e2d58d8b3bcdf1abadec7829054f90dda9805aab56c77333024b9d0a507daed",
 "ffff00007fffd5555ffffdddde38e38138152151e6e58f6a0745f31d2b44ffd1",
 "ffffffff000000007fffffffd55555555ffffffffdddddddde38e38e38d68d68",
 "ffffffffffff0000000000007fffffffffffd555555555555ffffffffffffddd"};

static void mul_grid(mpz_t out,const mpz_t a,const mpz_t b) {
    mpz_mul(out,a,b);
    mpz_fdiv_q_2exp(out,out,BITS);
}

static void tables(void) {
    mpz_inits(one,logtwo,rsmall,r2,r3,poly,scratch,NULL);
    mpz_set_ui(one,1);mpz_mul_2exp(one,one,BITS);
    mpz_set_str(logtwo,"b17217f7d1cf79abc9e3b39803f2f6af40f343267298b62d8a0d175b8baafa2b",16);
    for (unsigned t=0;t<4;t++) {
        unsigned count=t==0?160:TABLE;
        mpz_set_str(scratch,bases[t],16);
        mpz_init_set(exp_lut[t][0],one);
        for (unsigned i=1;i<count;i++) {
            mpz_init(exp_lut[t][i]);
            mul_grid(exp_lut[t][i],exp_lut[t][i-1],scratch);
        }
    }
}

static void exp_minus(mpz_t out,const mpz_t x) {
    if(mpz_sgn(x)<0 || mpz_size(x)>5) exit(3);
    unsigned long whole=mpz_getlimbn(x,4);
    if(whole>=160){mpz_set_ui(out,0);return;}
    uint64_t f=mpz_getlimbn(x,3);
    mul_grid(out,exp_lut[0][whole],exp_lut[1][f>>48]);
    mul_grid(out,out,exp_lut[2][(f>>32)&65535]);
    mul_grid(out,out,exp_lut[3][(f>>16)&65535]);
    mpz_fdiv_r_2exp(rsmall,x,208);
    mul_grid(r2,rsmall,rsmall);mul_grid(r3,r2,rsmall);
    mpz_sub(poly,one,rsmall);
    mpz_fdiv_q_2exp(r2,r2,1);mpz_add(poly,poly,r2);
    mpz_fdiv_q_ui(r3,r3,6);mpz_sub(poly,poly,r3);
    mul_grid(out,out,poly);
}

int main(void) {
    tables();
    mpz_t lam,z2,c,x,w,prod,q[MAXROW],b[MAXROW],yscale,cap;
    mpz_inits(lam,z2,c,x,w,prod,yscale,cap,NULL);
    for (int j=0;j<MAXROW;j++) {mpz_init(q[j]);mpz_init(b[j]);}
    char num[256];int first,last;
    while(scanf("%255s %d %d",num,&first,&last)==3) {
        if(first<1 || first>last || last>MAXROW || mpz_set_str(lam,num,10)) return 2;
        if(mpz_cmp(lam,one)<=0) return 2;
        mul_grid(z2,lam,lam);
        mpz_add(c,one,z2);mul_grid(c,c,logtwo);mpz_fdiv_q_ui(c,c,5);
        mpz_set(q[0],one);
        for(int i=1;i<last;i++) mul_grid(q[i],q[i-1],lam);
        mpz_mul_ui(cap,one,119);
        if(mpz_cmp(q[last-1],cap)>0)return 4;
        for(int i=0;i<last;i++) {
            mul_grid(x,q[i],q[i]);mul_grid(x,x,c);
            exp_minus(w,x);mul_grid(yscale,z2,q[i]);mul_grid(b[i],yscale,w);
            for(int s=0;s<i;s++) {
                mpz_sub(x,q[i],q[s]);mul_grid(x,x,x);mul_grid(x,x,c);
                exp_minus(w,x);mul_grid(prod,w,b[s]);mpz_sub(b[i],b[i],prod);
            }
            mpz_mul_ui(cap,one,10);
            if(mpz_cmpabs(b[i],cap)>0) return 5;
            if(i+1>=first)gmp_printf(" %Zd",b[i]);
        }
        puts("");
    }
    return ferror(stdin)!=0;
}
