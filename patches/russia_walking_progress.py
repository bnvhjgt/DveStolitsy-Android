"""Walking progress from Moscow to Vladivostok, persisted as virtual journey."""
from pathlib import Path
def edit(path,old,new):
 p=Path(path);s=p.read_text()
 if s.count(old)!=1:raise SystemExit(f'WALK_PATCH_ANCHOR {path} count={s.count(old)}')
 p.write_text(s.replace(old,new))
 print('WALK_PATCHED',path)
edit('src/life.hpp',
'''    int virtualCity=0; // index in russiaCities, 0=Москва''',
'''    int virtualCity=0; // index in russiaCities, 0=Москва
    int walkDestination=-1;
    double walkProgressKm=0.;''')
edit('src/life.cpp',
'''    out<<"CITYV1 "<<virtualCity<<"\\n";''',
'''    out<<"CITYV1 "<<virtualCity<<"\\n";
    out<<"WALKV1 "<<walkDestination<<" "<<walkProgressKm<<"\\n";''')
edit('src/life.cpp',
'''    if(auto at=data.find("\\nCITYV1 ");at!=string::npos){''',
'''    if(auto at=data.find("\\nWALKV1 ");at!=string::npos){
        istringstream walk(data.substr(at+8));
        if(!(walk>>walkDestination>>walkProgressKm) ||
           walkDestination< -1 || walkDestination>=68 ||
           !(walkProgressKm>=0. && walkProgressKm<50000.))return false;
    }
    if(auto at=data.find("\\nCITYV1 ");at!=string::npos){''')
edit('src/daily.cpp',
'''        c.label(string("Вы в городе: ")+russiaCities[l.virtualCity].name,
            right,y+232,14.,ink,false,Left,rw);
        button({right,y+296,rw,45},"Купить и прибыть",ArrowIcon,[this]{''',
'''        c.label(string("Вы в городе: ")+russiaCities[l.virtualCity].name,
            right,y+232,14.,ink,false,Left,rw);
        // Walking is a saved virtual journey. It does not claim to be a
        // continuous 3D road across Russia.
        button({right,y+249,rw,40},
            l.walkDestination==selectedCity?"Пешком +5 км":"Начать пеший путь",
            WalkIcon,[this]{
                if(life.virtualCity==selectedCity){
                    life.message("Вы уже в этом городе",real);return;
                }
                if(life.walkDestination!=selectedCity){
                    life.walkDestination=selectedCity;
                    life.walkProgressKm=0.;
                    life.message(string("Пеший маршрут: ")+
                        russiaCities[life.virtualCity].name+" — "+
                        russiaCities[selectedCity].name,real);
                }else{
                    life.walkProgressKm+=5.;
                    const double total=russiaDistanceKm(life.virtualCity,selectedCity);
                    if(life.walkProgressKm>=total){
                        life.virtualCity=selectedCity;
                        life.walkDestination=-1;
                        life.walkProgressKm=0.;
                        life.message(string("Пешком прибыли в ")+
                            russiaCities[selectedCity].name,real);
                    }else{
                        life.message(string("Пройдено пешком ")+
                            to_string(int(life.walkProgressKm))+" км из "+
                            to_string(int(total+.5))+" км",real);
                    }
                }
                saveState();
            },PlainButton,12.);
        button({right,y+296,rw,45},"Купить и прибыть",ArrowIcon,[this]{''')
