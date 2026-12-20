"""Expose a dedicated Housing tab with four rentable options in native UI."""
from pathlib import Path

def replace(path,old,new):
    p=Path(path)
    s=p.read_text()
    if new in s:
        print("ALREADY",path)
        return
    if s.count(old)!=1:
        raise SystemExit(f"HOUSING_PATCH_MISMATCH {path}: {s.count(old)}")
    p.write_text(s.replace(old,new))
    print("HOUSING_PATCHED",path)

replace('src/life.hpp',
    'WorkTask,Market};',
    'WorkTask,Market,HousingTab};')
replace('src/life.hpp',
    'int rent()const{return kind==1?5000:kind==2?15000:0;}',
    '''static int price(int kind){return kind==1?5000:kind==2?9000:kind==3?11000:kind==4?15000:0;}
    int rent()const{return price(kind);}
    bool book(int choice,int today,int& cash){
        const int cost=price(choice);
        const int start=choice==kind?max(today,nextRentDay):today;
        if(!cost || cash<cost || start>365*100-30)return false;
        cash-=cost;
        kind=choice;
        nextRentDay=start+30;
        return true;
    }''')
replace('src/life.cpp',
    'housing.kind>2',
    'housing.kind>4')
p=Path('src/daily.cpp')
s=p.read_text()
old='''        case 20:
        case 21: {
            const int kind=code==20?1:2,cost=kind==1?5000:15000;
            if(!pay(cost))return;
            l.housing.kind=kind;l.housing.nextRentDay=l.days+30;
            l.message(kind==1?"Общежитие арендовано на 30 дней":"Квартира арендована на 30 дней",real);
            SDL_Log("DV170_HOUSING rented=%d next=%d",kind,l.housing.nextRentDay);
            break;
        }'''
new='''        case 20:
        case 21:
        case 24:
        case 25: {
            // Native housing_rent() action, used by HousingTab buttons.
            const int kind=code==20?1:code==24?2:code==25?3:4;
            static const char* names[]={"","Общежитие","Хрущёвка","Комната","Квартира"};
            if(!l.housing.book(kind,l.days,l.pocket)){
                l.message(l.pocket<HousingSystem::price(kind)?"Не хватает наличных для аренды":
                    "Достигнут предельный срок аренды",real);
                return;
            }
            l.active=true;
            l.message(string(names[kind])+" • Аренда оплачена до дня "+to_string(l.housing.nextRentDay),real);
            SDL_Log("DV170_HOUSING rented=%d next=%d",kind,l.housing.nextRentDay);
            break;
        }'''
if s.count(old)!=1:raise SystemExit('HOUSING_PATCH_MISMATCH daily action')
s=s.replace(old,new)
old='''    for(int i=0;i<10;i++){
        int current=l.tab==Study || l.tab==WorkTask?Jobs:l.tab==ShopView?CityTab:l.tab;
        button({x0+12,y0+73+i*43.1,174,39.},menuNames[i],menuIcons[i],[this,i]{openLife(i);},
            current==i?GoldButton:GlassButton,14.7);
    }'''
new='''    for(int i=0;i<11;i++){
        int current=l.tab==Study || l.tab==WorkTask?Jobs:l.tab==ShopView?CityTab:l.tab;
        const bool housingButton=i==10;
        button({x0+12,y0+73+i*39.0,174,36.},
            housingButton?"Жильё":menuNames[i],housingButton?HomeIcon:menuIcons[i],
            [this,i]{openLife(i==10?HousingTab:i);},
            current==(housingButton?HousingTab:i)?GoldButton:GlassButton,14.3);
    }'''
if s.count(old)!=1:raise SystemExit('HOUSING_PATCH_MISMATCH sidebar')
s=s.replace(old,new)
old='''    if(l.tab==Today)title="Мой день";'''
new='''    if(l.tab==Today)title="Мой день";
    if(l.tab==HousingTab)title="Аренда жилья";'''
if s.count(old)!=1:raise SystemExit('HOUSING_PATCH_MISMATCH title')
s=s.replace(old,new)
old='''    }else if(l.tab==Market){
        txt("Продукты и транспорт • игровые цены",18,18.);'''
new='''    }else if(l.tab==HousingTab){
        txt("Выберите жильё • оплата за 30 игровых дней",6,17.);
        static const char* names[]={"Общежитие","Хрущёвка","Комната","Квартира"};
        static constexpr int actions[]={20,24,25,21};
        for(int i=0;i<4;i++){
            const int kind=i+1;
            const double dy=50+i*76.;
            c.round({x,y+dy,span,69},10,0xe3ebe2);
            c.label(names[i],x+14,y+dy+22,17.,ink,true,Left,span*.42);
            c.label(l.rub(HousingSystem::price(kind))+" / 30 дней",x+14,y+dy+48,13.,faint,false,Left,span*.43);
            button({x+span*.58,y+dy+12,span*.39,44},
                l.housing.kind==kind?"Продлить аренду":"Арендовать",
                HomeIcon,act(actions[i]),GoldButton,14.);
        }
        txt(l.housing.kind?
            "Аренда оплачена до игрового дня "+to_string(l.housing.nextRentDay):
            "Сейчас жильё не арендовано",374,15.,sea);
        footer="Продление добавляет 30 дней к оплаченному сроку. При смене жилья срок начинается заново.";
    }else if(l.tab==Market){
        txt("Продукты и транспорт • игровые цены",18,18.);'''
if s.count(old)!=1:raise SystemExit('HOUSING_PATCH_MISMATCH screen')
s=s.replace(old,new)
p.write_text(s)
print('HOUSING_PATCHED src/daily.cpp')
