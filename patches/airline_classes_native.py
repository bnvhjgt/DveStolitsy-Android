from pathlib import Path
def edit(path,old,new):
 p=Path(path);s=p.read_text()
 if new in s:print('ALREADY',path);return
 if s.count(old)!=1:raise SystemExit(f'PATCH_MISMATCH {path}: {s.count(old)}')
 p.write_text(s.replace(old,new));print('PATCHED',path)
edit('src/air.hpp','    int airline=0,seat=1,depart=0,paid=0,beverage=0,view=0,speed=1;', '    int airline=0,seat=1,depart=0,paid=0,beverage=0,view=0,speed=1,travelClass=0;')
edit('src/air.hpp','    int fare()const{return (airline?3590:4650)+(luggage?1390:0);}', '''    int fare()const{
        static constexpr int multiplier[]={100,135,300};
        int index=travelClass>=0 && travelClass<3?travelClass:0;
        return ((airline?3590:4650)*multiplier[index]+99)/100+(luggage?1390:0);
    }''')
edit('src/flight.cpp','       <<" "<<foot.x<<" "<<foot.z<<"\\n";', '       <<" "<<foot.x<<" "<<foot.z<<" "<<travelClass<<"\\n";')
edit('src/flight.cpp','             >>t.beverage>>t.view>>t.speed>>t.seconds>>t.step>>t.look>>t.tilt>>t.foot.x>>t.foot.z))return false;', '''             >>t.beverage>>t.view>>t.speed>>t.seconds>>t.step>>t.look>>t.tilt>>t.foot.x>>t.foot.z))return false;
    // Optional AIR1 extension: old saves without travelClass remain valid.
    string extra;getline(in,extra);
    if(!extra.empty()){
        istringstream extension(extra);
        if(!(extension>>t.travelClass))return false;
    }''')
edit('src/flight.cpp','       t.airline<0 || t.airline>1 || t.depart<0 || t.depart>=1440 ||', '       t.airline<0 || t.airline>1 || t.travelClass<0 || t.travelClass>2 || t.depart<0 || t.depart>=1440 ||')
edit('src/airticket.cpp','    c.label("Эконом   ·   Ручная кладь до 10 кг",x2,y+187.,14.3,faint,false);', '''    static const char* classes[]={"Эконом","Комфорт","Бизнес"};
    c.label(string(classes[t.travelClass])+"   ·   Ручная кладь до 10 кг",x2,y+187.,14.3,faint,false);''')
edit('src/airticket.cpp','    c.label("Стоимость рейса",x2,y+288.,15.1,faint,true);', '''    button({x2,y+267,w2,36.},string("Класс: ")+classes[t.travelClass]+"  ·  сменить",SwapIcon,[this]{
        air.trip.travelClass=(air.trip.travelClass+1)%3;
    },PlainButton,13.5);
    c.label("Стоимость рейса",x2,y+324.,15.1,faint,true);''')
edit('src/airticket.cpp','    c.label(life.rub(t.fare()),r,y+288,21.8,ink,true,Right);','    c.label(life.rub(t.fare()),r,y+324,21.8,ink,true,Right);')
