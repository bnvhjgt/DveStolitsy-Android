from pathlib import Path

def edit(file, old, new):
    p=Path(file)
    s=p.read_text()
    if new in s:
        print('ALREADY_FIXED',file)
        return
    if s.count(old)!=1:
        raise SystemExit(f'Expected one match in {file}, got {s.count(old)}: {old[:70]}')
    p.write_text(s.replace(old,new))
    print('PATCHED',file)

edit('src/base.hpp',
    'int pick(int n){return int(next()%n);}',
    'int pick(int n){return n>0?int(next()%u32(n)):0;}')
edit('src/canvas.cpp',
    'void Canvas::arc(P c,double r,double a,double b,double width,Color col,int steps){\n    P u=dir(a);',
    'void Canvas::arc(P c,double r,double a,double b,double width,Color col,int steps){\n    if(steps<=0 || r<=0 || width<=0)return;\n    P u=dir(a);')
edit('src/canvas.cpp',
    '    double tail=measure("…",px,bold),w=0;\n    size_t i=0;',
    '    double tail=measure("…",px,bold),w=0;\n    if(tail>lim)return "";\n    size_t i=0;')
edit('src/postcards.cpp',
    '    if(!planet.diary.abroad() && ride.active())id=214+guide.routes[ride.line].type;',
    '    if(!planet.diary.abroad() && ride.active() && ride.line>=0 && size_t(ride.line)<guide.routes.size())id=214+guide.routes[ride.line].type;')
edit('src/postcards.cpp',
    '    else if(ride.active())name=guide.routes[ride.line].name();',
    '    else if(ride.active() && ride.line>=0 && size_t(ride.line)<guide.routes.size())name=guide.routes[ride.line].name();')
edit('src/postcards.cpp',
    '    if(name.empty() || name.size()>185)name=planet.earth.list[country].city;',
    '    if((name.empty() || name.size()>185) && country>=0 && size_t(country)<planet.earth.list.size())name=planet.earth.list[country].city;')
