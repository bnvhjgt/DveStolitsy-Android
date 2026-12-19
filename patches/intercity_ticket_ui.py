from pathlib import Path
def edit(path,old,new):
 p=Path(path);s=p.read_text()
 if new in s:
  print('ALREADY',path);return
 if s.count(old)!=1:raise SystemExit(f'PATCH_MISMATCH {path}: {s.count(old)}')
 p.write_text(s.replace(old,new));print('PATCHED',path)
edit('src/game.hpp',
 '    int line=1,from=0,to=1,focus=2,first=0,city=1;',
 '    int line=1,from=0,to=1,focus=2,first=0,city=1,travelClass=0;')
edit('src/tickets.cpp',
 '#include "style.hpp"',
 '#include "style.hpp"'+chr(10)+'#include "intercity_catalog.hpp"')
edit('src/tickets.cpp',
 '    if(life.active)depart="Купить билет  ·  "+life.rub(fare(type,length));',
 '''    if(life.active){
        static constexpr int rates[]={100,160,300};
        int selected=clamp(ticket.travelClass,0,2);
        int base=fare(type,length);
        int total=int((long long)base*rates[selected]/100);
        depart="Купить билет  ·  "+life.rub(total);
    }''')
edit('src/tickets.cpp',
 '    button({x,departY,w1,50.},depart,PlayIcon,',
 '''    if(type==Bus || type==Express || type==Local){
        static const char* labels[]={"Эконом","Комфорт","Люкс"};
        int cls=clamp(ticket.travelClass,0,2);
        button({x,departY-40.,w1,33.},string("Класс билета: ")+labels[cls]+" · сменить",SwapIcon,
            [this]{ticket.travelClass=(ticket.travelClass+1)%3;},PlainButton,13.0);
    }
    button({x,departY,w1,50.},depart,PlayIcon,''')
edit('src/game.cpp',
 '        int price=fare(rt.type,abs(rt.stops.at(source).d-rt.stops.at(destination).d));',
 '''        int price=fare(rt.type,abs(rt.stops.at(source).d-rt.stops.at(destination).d));
        if(page==TicketPage && (rt.type==Bus || rt.type==Express || rt.type==Local)){
            static constexpr int rates[]={100,160,300};
            int cls=clamp(ticket.travelClass,0,2);
            price=int((long long)price*rates[cls]/100);
        }''')
