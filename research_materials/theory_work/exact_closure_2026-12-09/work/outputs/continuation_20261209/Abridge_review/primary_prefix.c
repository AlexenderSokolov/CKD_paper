/* Independent maximal-chain finite row. Uses only the reviewer's Gaussian
   fixed-point engine. Returns all prefix coefficients for one real node. */
#define main unused_gaussian_scan
#include "independent_prefix.c"
#undef main
int main(void) {
    mpz_inits(scale,tmp_x,resid,poly,term,l2,rv,NULL);
    mpz_set_ui(scale,1); mpz_mul_2exp(scale,scale,256);
    assert(gmp_scanf("%Zd",l2)==1);
    table(e8,144*256);table(e24,65536);table(e40,65536);
    mpz_t lam,q[81],u[81],C,lsq,src,del,w,v,A,B;
    mpz_inits(lam,C,lsq,src,del,w,v,A,B,NULL);
    for(int i=0;i<=80;i++) mpz_inits(q[i],u[i],NULL);
    int T;
    while(gmp_scanf("%Zd %d",lam,&T)==2) {
        assert(1<=T && T<=80);
        mfix(lsq,lam,lam);mpz_add(A,scale,lsq);mfix(C,A,l2);
        mpz_mul_ui(C,C,2);mpz_mul_2exp(C,C,256);mpz_add(B,lam,scale);
        mpz_fdiv_q(C,C,B);mpz_fdiv_q_ui(C,C,5);
        mpz_set(q[1],scale);mpz_set(u[1],lsq);
        for(int i=2;i<=T;i++) {
            mfix(q[i],q[i-1],lam);
            assert(mpz_getlimbn(q[i],4)<10000);
            mfix(del,q[i],q[i]);mpz_sub(del,del,scale);mfix(del,del,C);
            gaussian(w,del);mfix(v,lsq,q[i]);mfix(src,v,w);
            if(i%2==0)mpz_neg(src,src);
            mpz_add(u[i],u[i-1],src);
            for(int j=1;j<i-1;j++) {
                mpz_sub(A,q[i],q[j]);mpz_sub(B,q[i],q[j+1]);
                mfix(del,A,B);mfix(del,del,C);gaussian(w,del);mfix(v,w,u[j]);
                if((i-j+1)%2)mpz_sub(u[i],u[i],v); else mpz_add(u[i],u[i],v);
            }
            assert(mpz_cmpabs(u[i],scale)<0 || mpz_getlimbn(u[i],4)<10);
        }
        for(int i=1;i<=T;i++) gmp_printf("%Zd ",u[i]);
        puts("");
    }
    return ferror(stdin)!=0;
}
