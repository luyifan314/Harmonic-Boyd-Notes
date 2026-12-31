// Exact positive-root tree. Compile with -O3 -fopenmp -lgmpxx -lgmp.
// Arguments: odd prime p and precision N, both positive small integers.
#include <gmpxx.h>
#include <vector>
#include <utility>
#include <iostream>
#include <algorithm>
#include <cassert>
#include <omp.h>
using Z=mpz_class;
using V=std::vector<Z>;
using Pair=std::pair<Z,Z>;
Z inverse(const Z& a, const Z& m) {
    Z r;
    int ok=mpz_invert(r.get_mpz_t(),a.get_mpz_t(),m.get_mpz_t());
    assert(ok);
    return r;
}
// Interpolate the complete unit blocks through successive integer values.
// The truncated geometric expansion proves degree <= N modulo p^N.
// Take extra precision for dividing by N! in the Newton expansion.
V complete(int p,int N,const Z& mod) {
    Z extra=mod;
    for(int r=N/p;r;r/=p) for(int i=0;i<r;i++) extra*=p;
    V values(N+1);
    for(int i=0;i<N;i++){
        values[i+1]=values[i];
        for(int j=1;j<p;j++) values[i+1]+=inverse(p*i+j,extra);
        values[i+1]%=extra;
    }
    V newton(N+1);
    Z unit=1, power=1;
    for(int i=0;i<=N;i++){
        if(i){
            int d=i;
            while(d%p==0){power*=p;d/=p;}
            unit=unit*d%mod;
        }
        assert(values[0]%power==0);
        newton[i]=(values[0]/power)*inverse(unit,mod)%mod;
        for(int j=0;j<N-i;j++) values[j]=(values[j+1]-values[j])%extra;
    }
    V coeff(N+1);
    coeff[0]=newton[N];
    for(int i=N-1;i>=0;i--){
        for(int j=N-i;j>0;j--) coeff[j]=(coeff[j-1]-i*coeff[j])%mod;
        coeff[0]=(newton[i]-i*coeff[0])%mod;
    }
    return coeff;
}
Z evaluate(const V& c,const Z& z,const Z& mod,int width){
    V b(width+1);b[0]=1;
    for(int k=1;k<=width;k++) b[k]=b[k-1]*z%mod;
    Z r=0;
    for(int i=(int(c.size())-1)/width*width;i>=0;i-=width){
        r*=b[width];
        for(int j=0;j<width && i+j<int(c.size());j++)
            mpz_addmul(r.get_mpz_t(),b[j].get_mpz_t(),c[i+j].get_mpz_t());
        r%=mod;
    }
    return r;
}
int main(int argc,char**argv) {
    assert(argc==3);
    int p=std::stoi(argv[1]),N=std::stoi(argv[2]);
    assert(p>2 && p<10000 && N>0 && N<10000);
    Z mod;
    mpz_ui_pow_ui(mod.get_mpz_t(),p,N);
    V coeff=complete(p,N,mod);
    std::vector<std::vector<int>> good(p);
    good[0].push_back(0);
    int sum=0;
    for(int d=1;d<p;d++){
        sum=(sum+inverse(d,p).get_si())%p;
        good[sum].push_back(d);
    }
    std::vector<Pair> front={{0,0}};
    long total=0;
    Z maxz=0;
    int level=0;
    for(int i=0;i<N && !front.empty();i++) {
        level=i+1;
        for(auto &a:coeff)a%=mod;
        while(!coeff.empty() && coeff.back()==0) coeff.pop_back();
        std::vector<Pair> nxt;
        #pragma omp parallel
        {
            std::vector<Pair> mine;
            #pragma omp for schedule(dynamic,4)
            for(long j=0;j<long(front.size());j++){
                const auto &[z,y]=front[j];
                auto &digits=good[mpz_fdiv_ui(y.get_mpz_t(),p)];
                if(digits.empty())continue;
                Z r=p*z, den=1,num=0, value=coeff.empty()?Z(0):evaluate(coeff,z,mod,16);
                int last=0;
                for(int e:digits) {
                    if(i==0 && e==0)continue;
                    for(int l=last+1;l<=e;l++) {
                        num=(num*(r+l)+den)%mod;
                        den=(den*(r+l))%mod;
                    }
                    last=e;
                    Z diff=(y-value-num*inverse(den,mod))%mod;
                    if(diff<0)diff+=mod;
                    assert(diff%p==0);
                    mine.emplace_back(r+e,diff/p);
                }
            }
            #pragma omp critical
            nxt.insert(nxt.end(),mine.begin(),mine.end());
        }
        front.swap(nxt);
        for(auto &node:front) maxz=std::max(maxz,node.first);
        total+=front.size();
        mod/=p;
        std::cout<<level<<' '<<front.size()<<' '<<total<<std::endl;
    }
    std::cout<<"p "<<p<<" depth "<<level<<" end "<<front.size()<<" closed "<<(front.empty()?"True":"False")
             <<" total "<<total<<" maximum "<<maxz<<std::endl;
}
