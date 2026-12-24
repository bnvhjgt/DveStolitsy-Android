#include "cottage.hpp"
#include "air.hpp"
#include "journey.hpp"
#include <cassert>
using namespace dv;
int main(){
    for(bool small:{false,true})for(int cls:{0,1,2})for(int i=0;i<9;i++){
        Aircraft a{small};
        assert(a.hasSeat(cls,a.seatColumn(i)) && a.row(i)<=a.rows());
    }
    size_t nearMax=0,farMax=0;
    for(int i=0;i<256;++i){
        Random rng(i);
        P p{210000.,-180000.};
        double w=rng.range(4.45,6.45),d=rng.range(4.8,6.9),h=rng.range(3.17,3.85);
        int side=i%2?1:-1;
        for(bool hd:{false,true}){
            Mesh m(p);
            cottage(m,p,w,d,h,side,i,hd);
            auto& peak=hd?nearMax:farMax;
            peak=max(peak,m.size());
            assert(m.size()>0 && m.size()%3==0 && m.size()<650);
            for(auto& v:m.v){
                assert(abs(v.x)<7 && abs(v.z)<8.5 && v.y>=0 && v.y<10);
            }
            for(size_t j=0;j<m.size();j+=3){
                auto point=[&](size_t n){auto& t=m.v[j+n];return V(t.x,t.y,t.z);};
                auto n=(point(1)-point(0)).cross(point(2)-point(0));assert(n.dot(n)>1.e-10);
            }
        }
    }
    assert(farMax<=48 && nearMax>farMax);
    for(int k:{Metro,Tram})for(int c:{0,1,2})assert(ridePrice(k,83,c)==83);
    for(int k:{Local,Bus,Express}){
        assert(ridePrice(k,100,1)==160 && ridePrice(k,100,2)==300);
        assert(rideClass(k,3)==0 && rideClass(k,-1)==0);
    }
    printf("256 cottages OK, near/far vertices %zu/%zu, fares OK\n",nearMax,farMax);
}
