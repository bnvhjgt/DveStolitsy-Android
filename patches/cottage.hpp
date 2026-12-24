#pragma once
#include "render.hpp"

namespace dv {
// Only axis-aligned homes created by Scene::district use this mesh.
// The sign of front points toward the nearest east-west street.
inline void cottage(Mesh& m,P p,double x,double z,double h,int front,u32 seed,bool hd){
    constexpr u32 siding[]={0x67988b,0xb67a47,0x7797a8,0xbc9757,0x875544,0xc1b48f,0x59847b};
    constexpr u32 iron[]={0x5d666b,0x803c32,0x44615b,0x526984,0x93513e};
    Color paint=pick(siding,seed), roof=pick(iron,hash32(seed));
    Color trim=seed%3?0xfff1cc:0xd1f0e8;
    auto at=[&](double u,double v){return p+P{u,front*v};};
    const double rise=x*(.46+.06*(seed%4)),peak=h+rise;
    // Continuous gable roof with overhanging eaves even at low detail.
    for(int k:{-1,1}){
        P a=at(k*x,-z),b=at(k*x,z);
        m.wall(a,b,0,h,paint.times(k>0?.92:.76),Wood,3,2);
        P l=at(-x,k*z),r=at(x,k*z),top=at(0,k*z);
        m.wall(l,r,0,h,paint.times(k==1?1.:.83),Wood,3,2);
        m.tri({l,h},{r,h},{top,peak},paint.times(.88));
        double e=x+.38,low=h-.38*rise/x;
        P u=at(k*e,-z-.42),v=at(k*e,z+.42);
        m.face({u,low},{v,low},{at(0,z+.42),peak},{at(0,-z-.42),peak},
               roof.times(k>0?1.:.78),Roof,z,2);
        if(hd){
            m.wall(u,v,low-.13,low,trim.times(.82));
            for(int sign:{-1,1}){
                P edge=at(sign*e,k*(z+.42)),ridge=at(0,k*(z+.42));
                m.face({edge,low-.13},{ridge,peak-.13},{ridge,peak},{edge,low},trim);
            }
        }
    }
    if(!hd)return;
    // Boards and trim are offset in depth, without coplanar overlays.
    auto panel=[&](double mid,double width,double y,double height,double offset,Color color){
        m.wall(at(mid-width*.5,z+offset),at(mid+width*.5,z+offset),y,y+height,color);
    };
    panel(0,2*x,0,.39,.025,0x615b55);
    for(int k:{-1,1}){
        panel(k*(x-.09),.18,.39,h-.39,.03,trim);
        double u=k*x*.58;
        panel(u,1.56,.87,1.68,.04,trim);
        panel(u,1.32,1.,1.39,.072,0x354d5a);
        panel(u,.072,1.,1.39,.095,trim);
        panel(u,1.32,1.89,.08,.102,trim);
        panel(u,1.76,2.52,.15,.086,trim);
        panel(u,1.7,.82,.11,.086,trim);
        P a=at(k*(x+.025),0),d{0,.66};
        for(double shift:{-.51,.51}){
            P c=a+P{0,z*shift};
            m.wall(c-d,c+d,.91,2.48,trim);
            P s=c+P{k*.04,0};
            m.wall(s-d*.84,s+d*.84,1.04,2.35,0x425b69);
        }
    }
    panel(0,1.27,.27,2.17,.04,trim);
    panel(0,1.04,.27,2.06,.075,0x513d30);
    panel(0,.68,1.53,.52,.11,0x82999d);
    panel(0,1.,h+.27,.82,.045,trim);
    panel(0,.8,h+.37,.62,.07,0x3e5059);
    m.box({at(0,z+.52),0},2.22,.31,1.03,0,0x796550);
    m.box({at(0,z+1.23),0},2.22,.155,.39,0,0x918170);
    for(int k:{-1,1})m.box({at(k*.96,z+.87),.31},.12,2.2,.12,0,trim);
    m.box({at(0,z+.61),2.51},2.63,.15,1.21,0,roof);
    P stack=at((seed%2?1.:-1.)*.86,-z*.47);
    m.box({stack,peak-1.1},.56,1.98,.56,0,0x914d38);
    m.box({stack,peak+.88},.72,.13,.72,0,0x59514e);
}
}
