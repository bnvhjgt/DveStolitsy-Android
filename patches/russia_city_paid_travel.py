"""Replace disabled city travel with paid virtual travel and persisted city state."""
from pathlib import Path
def edit(path,old,new):
 p=Path(path);s=p.read_text()
 if s.count(old)!=1:raise SystemExit(f'CITY_TRAVEL_ANCHOR {path} count={s.count(old)}')
 p.write_text(s.replace(old,new));print('CITY_TRAVEL_PATCHED',path)
edit('src/life.hpp',
'''    HousingSystem housing;
    CivilServiceSystem service;''',
'''    HousingSystem housing;
    int virtualCity=0; // index in russiaCities, 0=Москва
    CivilServiceSystem service;''')
edit('src/life.cpp',
'''    out<<"LIFE3 1 "<<housing.kind''',
'''    out<<"CITYV1 "<<virtualCity<<"\\n";
    out<<"LIFE3 1 "<<housing.kind''')
edit('src/life.cpp',
'''    if(auto at=data.find("\\nLIFE3 ");at!=string::npos){''',
'''    if(auto at=data.find("\\nCITYV1 ");at!=string::npos){
        istringstream location(data.substr(at+8));
        if(!(location>>virtualCity) || virtualCity<0 || virtualCity>=68)return false;
    }
    if(auto at=data.find("\\nLIFE3 ");at!=string::npos){''')
edit('src/daily.cpp',
'''        static int cityPage=0,selectedCity=0,originCity=0,travelMode=1;''',
'''        static int cityPage=0,selectedCity=0,travelMode=1;''')
edit('src/daily.cpp',
'''        const double km=russiaDistanceKm(originCity,selectedCity);''',
'''        const double km=russiaDistanceKm(l.virtualCity,selectedCity);''')
edit('src/daily.cpp',
'''        button({right,y+242,rw,43},"Отправление отсюда",MapIcon,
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
        footer="Справочник и расчёт расстояний. Новые 3D-локации пока не созданы.";''',
'''        c.label(string("Вы в городе: ")+russiaCities[l.virtualCity].name,
            right,y+232,14.,ink,false,Left,rw);
        button({right,y+296,rw,45},"Купить и прибыть",ArrowIcon,[this]{
            const int from=life.virtualCity,to=selectedCity;
            if(from==to){
                life.message("Вы уже в этом городе",real);return;
            }
            const double distance=russiaDistanceKm(from,to);
            const int cost=int(distance*(travelMode==2?8.:2.5)+.5);
            if(life.pocket<cost){
                life.message("Недостаточно денег для билета",real);return;
            }
            life.pocket-=cost;
            life.virtualCity=to;
            static const char* modes[]={"автобус","поезд","самолёт"};
            life.message(string("Прибыли в ")+russiaCities[to].name+
                ". "+modes[travelMode]+", "+to_string(int(distance+.5))+
                " км. Цена "+life.rub(cost),real);
            SDL_Log("DV170_CITY_TRAVEL arrived=%s mode=%d km=%.0f fare=%d",
                russiaCities[to].name,travelMode,distance,cost);
            saveState();
        },GoldButton,12.);
        footer="Виртуальное прибытие без 3D-карты. Москва и Петербург не изменены.";''')
