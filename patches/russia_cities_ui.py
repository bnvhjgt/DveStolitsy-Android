from pathlib import Path
def edit(path,old,new):
 p=Path(path);s=p.read_text()
 if s.count(old)!=1:raise SystemExit('CITY_UI_ANCHOR '+path+' '+str(s.count(old)))
 p.write_text(s.replace(old,new));print('CITY_UI_PATCHED',path)
edit('src/life.hpp','HousingTab,ServiceTab,ConcertTab};','HousingTab,ServiceTab,ConcertTab,RussiaCitiesTab};')
edit('src/menus.cpp',
'''    button({21,135,173,44},"Карта ЦФО",MapIcon,[this]{openLife(RegionTab);},GlassButton,15.);''',
'''    button({21,135,173,44},"Карта ЦФО",MapIcon,[this]{openLife(RegionTab);},GlassButton,15.);
    button({w-194,235,173,44},"Города России",MapIcon,[this]{openLife(RussiaCitiesTab);},GoldButton,14.);''')
edit('src/daily.cpp',
'''#include "style.hpp"''',
'''#include "style.hpp"
#include "russia_cities.hpp"''')
edit('src/daily.cpp',
'''    if(l.tab==ConcertTab)title="Концерты";''',
'''    if(l.tab==ConcertTab)title="Концерты";
    if(l.tab==RussiaCitiesTab)title="Города России";''')
edit('src/daily.cpp',
'''    }else if(l.tab==ServiceTab){''',
'''    }else if(l.tab==RussiaCitiesTab){
        // 68 cities, five rows per page. This is a directory, not a 3D map.
        static int cityPage=0,selectedCity=0,originCity=0,travelMode=1;
        const int maxPage=(russiaCityCount-1)/5;
        cityPage=clamp(cityPage,0,maxPage);
        selectedCity=clamp(selectedCity,0,russiaCityCount-1);
        c.label("Города России: "+to_string(russiaCityCount),x,y+18,18.,ink,true);
        for(int j=0;j<5;++j){
            const int k=cityPage*5+j;
            if(k>=russiaCityCount)break;
            button({x,y+47+j*51,span*.56,44},russiaCities[k].name,MapIcon,
                [k]{selectedCity=k;},k==selectedCity?GoldButton:PlainButton,14.3);
        }
        button({x,y+315,85,42},"Назад",BackIcon,[]{cityPage=max(0,cityPage-1);},PlainButton,13.);
        button({x+96,y+315,85,42},"Далее",ArrowIcon,[maxPage]{cityPage=min(maxPage,cityPage+1);},PlainButton,13.);
        c.label(to_string(cityPage+1)+" / "+to_string(maxPage+1),x+194,y+335,14.,faint);
        const double right=x+span*.6, rw=span*.4;
        c.label(russiaCities[selectedCity].name,right,y+57,20.,ink,true,Left,rw);
        c.label(fmt("%.3f, %.3f",russiaCities[selectedCity].lat,russiaCities[selectedCity].lon),
            right,y+90,14.,faint,false,Left,rw);
        const double km=russiaDistanceKm(originCity,selectedCity);
        const double speed=travelMode==0?60.:travelMode==1?80.:800.;
        const double rate=travelMode==2?8.:2.5;
        c.label(fmt("%.0f км • %.1f ч",km,km/speed),right,y+128,15.,ink,false,Left,rw);
        c.label(l.rub(int(km*rate+.5)),right,y+158,17.,teal,true,Left,rw);
        static const char* modes[]={"Автобус","Поезд","Самолёт"};
        button({right,y+188,rw,43},string(modes[travelMode])+" · сменить",SwapIcon,
            []{travelMode=(travelMode+1)%3;},PlainButton,13.);
        button({right,y+242,rw,43},"Отправление отсюда",MapIcon,
            []{originCity=selectedCity;},PlainButton,12.);
        // Reuse actual regional 3D travel only when city has an existing
        // location. Never claim a fabricated 3D scene is available.
        button({right,y+296,rw,45},"Поехать (если доступно)",ArrowIcon,[this]{
            for(int k=0;k<int(scene.city.places.size());++k){
                if(scene.city.places[k].name==russiaCities[selectedCity].name){
                    regionalTravel(k);return;
                }
            }
            life.message("Для этого города пока нет 3D-локации",real);
        },GoldButton,12.);
        footer="Справочник и расчёт расстояний. Новые 3D-локации пока не созданы.";
    }else if(l.tab==ServiceTab){''')
