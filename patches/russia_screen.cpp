#include "style.hpp"
#ifdef DV_PHONE
namespace dv {
namespace {
constexpr const char* travelModes[] = {"Автобус", "Поезд", "Самолёт"};
constexpr Icon travelIcons[] = {BusIcon, TrainIcon, AircraftIcon};
constexpr double speedKmh[] = {60., 80., 800.};

string kmText(double km) {
    if (km < 1.) return to_string(max(1, int(round(km * 1000.)))) + " м";
    return fmt("%.0f км", km);
}

void finishSearch(Life& l) {
    if (l.search) SDL_StopTextInput();
    l.search = false;
}
}

void Game::focusRussiaCity(int id) {
    finishSearch(life);
    life.query.clear();
    lifeSearch(); // The unfiltered list uses stable city IDs in catalogue order.
    if (!RussiaJourney::valid(id)) id=life.journey.city;
    life.choice = id;
    life.first = id / RussiaMenu::rows * RussiaMenu::rows;
}

void Game::russiaScreen(double x, double y, double span, string& footer) {
    auto& c = ui();
    auto& l = life;
    auto& trip = l.journey;
    auto& menu = l.travelMenu;
    const double left = span * .435, right = x + left + 18, rw = span - left - 18;
    const double end = right + rw;
    const int stamps = int(trip.visited.count());
    const int count = int(l.results.size());
    constexpr int rows = RussiaMenu::rows;
    footer = "Виртуальные маршруты • Расстояния по прямой. Поездка не меняет 3D-карту.";

    // Directory. Returning to a walk also clears a search that hides the destination.
    icon(AlbumIcon, {x+11,y+20}, 22, teal, 2.);
    c.label(fmt("Паспорт  %d / %d", stamps, russiaCityCount), x+29,y+20,15.,ink,true);
    if (trip.walking()) {
        const bool onRoute = count && l.results[l.choice]==trip.destination;
        button({x+left-146,y,146,40},onRoute?"Мой город":"К походу",onRoute?HomeIcon:WalkIcon,[this,onRoute]{
            focusRussiaCity(onRoute?life.journey.city:life.journey.destination);
        },TealButton,14.);
    } else if (stamps < russiaCityCount) {
        button({x+left-146,y,146,40},"Новый город",CompassIcon,[this]{
            focusRussiaCity(life.journey.nearestNewCity());
        },ChosenButton,13.);
    } else {
        c.label("Все города",x+left,y+20,14.,teal,true,Right);
    }
    button({x,y+49,left-52,43},l.query.empty()?"Поиск города":l.query,SearchIcon,[this]{
        life.travelMenu.prompt=RussiaMenu::None;
        life.search=true;
        SDL_StartTextInput();
    },l.search?ChosenButton:PlainButton,15.);
    button({x+left-44,y+49,44,43},"",CrossIcon,[this]{
        focusRussiaCity(life.journey.walking()?life.journey.destination:life.journey.city);
    },PlainButton);
    for (int j = 0; j < rows && l.first+j < count; ++j) {
        const int i = l.first+j, id = l.results[i];
        const bool selected = l.choice == i;
        const Rect b{x,y+102+j*49.,left,44};
        const Icon mark = id==trip.city ? HomeIcon : id==trip.destination ? WalkIcon :
                          trip.visited[id] ? CheckIcon : MapIcon;
        c.round(b,11,selected?sea:stone);
        icon(mark,{x+22,b.cy()},19.,selected?gold:trip.visited[id]?teal:faint,2.);
        c.label(russiaCities[id].name,x+41,b.cy(),15.,selected?milk:ink,true,Left,left-122);
        c.label(id==trip.city?"Здесь":kmText(russiaDistanceKm(trip.city,id)),
                b.r()-13,b.cy(),13.,selected?milk:sea,true,Right,68);
        action(b,[this,i]{
            finishSearch(life);
            life.choice=i;
            life.travelMenu.prompt=RussiaMenu::None;
        });
    }
    if (!count) {
        c.label("Город не найден",x+8,y+146,18.,ink,true);
        c.label("Введи часть названия или очисти поиск.",x+8,y+178,14.,faint,false,Left,left-8);
        return;
    }
    if (count > rows) {
        const int pages = (count + rows - 1) / rows;
        auto turn = [this,pages](int step) {
            finishSearch(life);
            life.first=((life.first/rows+step+pages)%pages)*rows;
            life.choice=life.first;
            life.travelMenu.prompt=RussiaMenu::None;
        };
        button({x,y+353,101,43},"Назад",BackIcon,[turn]{turn(-1);},PlainButton,14.);
        c.label(fmt("%d / %d",l.first/rows+1,pages),x+left*.5,y+374,14.,faint,true,Center);
        button({x+left-101,y+353,101,43},"Далее",ArrowIcon,[turn]{turn(1);},PlainButton,14.);
    }

    const int to = l.results[l.choice];
    const bool walking = trip.destination == to;
    const string name = russiaCities[to].name;
    const double km = russiaDistanceKm(trip.city,to);
    const double inner = right+18, width = rw-36;
    c.round({right,y,rw,134},16,felt);
    if (to == trip.city) {
        c.label("СЕЙЧАС ЗДЕСЬ",inner,y+26,13.,gold,true);
        c.label(name,inner,y+63,24.,milk,true,Left,width-60);
        c.label(fmt("%.3f, %.3f",russiaCities[to].lat,russiaCities[to].lon),
                inner,y+103,15.,muted,false);
        c.disk({end-48,y+66},30.,Color(0x285961));
        icon(CompassIcon,{end-48,y+66},38.,gold,2.);
        const int goal = stamps<5 ? 5 : stamps<15 ? 15 : stamps<35 ? 35 : russiaCityCount;
        const string rank = stamps<5 ? "Новичок" : stamps<15 ? "Путешественник" :
                            stamps<35 ? "Исследователь" : stamps<russiaCityCount ? "Знаток России" : "Все города";
        icon(StarIcon,{right+12,y+170},23.,teal,2.);
        c.label(rank,right+33,y+170,19.,ink,true);
        c.label(fmt("%d / %d",stamps,goal),end,y+170,16.,teal,true,Right);
        c.round({right,y+195,rw,8},4,lineTint);
        c.round({right,y+195,rw*stamps/goal,8},4,teal);
        c.label(stamps==russiaCityCount?"В паспорте есть все отметки!":
                "За первый визит в город ты получаешь отметку.",right,y+228,14.,faint,false,Left,rw);
        const int next = trip.walking()?trip.destination:trip.nearestNewCity();
        if (next >= 0) {
            c.round({right,y+257,rw,139},15,stone);
            c.label(trip.walking()?"Поход в процессе":"Ближайший новый город",inner,y+280,14.,sea,true);
            c.label(russiaCities[next].name,inner,y+310,19.,ink,true,Left,width-97);
            c.label(kmText(russiaDistanceKm(trip.city,next)),end-18,y+310,15.,sea,true,Right);
            button({inner,y+337,width,46},trip.walking()?"Продолжить поход":"Выбрать маршрут",
                   ArrowIcon,[this,next]{focusRussiaCity(next);},GoldButton,15.);
        }
        return;
    }

    // Route summary and precise final stretch, even when less than 1 km remains.
    c.line({inner+6,y+27},{inner+6,y+61},2,muted);
    c.disk({inner+6,y+27},5.,muted);
    c.disk({inner+6,y+61},7.,gold);
    c.label(russiaCities[trip.city].name,inner+25,y+27,15.,milk,false,Left,width-126);
    c.label(kmText(km),end-18,y+27,15.,gold,true,Right);
    c.label(name,inner+25,y+61,22.,milk,true,Left,width-25);
    if (walking) {
        const double done = trip.walked/km;
        c.label("Пройдено "+fmt("%.0f км",trip.walked)+"  •  Осталось "+kmText(km-trip.walked),
                inner,y+94,14.,milk,false,Left,width-48);
        c.label(to_string(min(99,int(done*100)))+"%",end-18,y+94,14.,gold,true,Right);
        c.round({inner,y+114,width,6},3,Color(0x43666b));
        if (done>0.) c.round({inner,y+114,max(3.,width*done),6},3,gold);
    } else {
        icon(trip.visited[to]?CheckIcon:StarIcon,{inner+7,y+102},18.,gold,2.);
        c.label(trip.visited[to]?"Уже в паспорте":"Новая отметка за первый визит",inner+25,y+102,14.,milk);
    }

    const int mode = menu.mode;
    const int cost = trip.fare(to,mode);
    auto persist = [this](const string& message) {
        if (saveState()) life.message(message,real);
        else life.message("Не удалось сохранить игру. Проверь свободное место.",real);
    };
    auto start = [this,to,name,persist] {
        finishSearch(life);
        if (life.journey.start(to)) persist("Начат поход • "+name);
    };
    if (menu.prompt != RussiaMenu::None) {
        const auto prompt = menu.prompt;
        const bool buy = prompt==RussiaMenu::BuyTicket;
        c.label(buy?"Подтвердить покупку?":prompt==RussiaMenu::ReplaceWalk?"Сменить маршрут?":"Прервать поход?",
                right,y+159,20.,ink,true);
        if (buy) {
            c.label(string(travelModes[mode])+"  •  "+l.rub(cost),right,y+191,17.,sea,true);
            c.label("После покупки останется "+l.rub(l.pocket-cost),right,y+217,15.,faint);
        }
        if (trip.walking()) {
            c.label(string("Текущий поход • ")+russiaCities[trip.destination].name,
                    right,y+249,15.,ink,true,Left,rw);
            c.label(fmt("Пройденные %.0f км не сохранятся.",trip.walked),
                    right,y+272,14.,ember,true,Left,rw);
        }
        // Keep confirmation outside the original hit area to guard against double taps.
        button({right,y+346,rw,50},"Отмена",BackIcon,[this]{
            life.travelMenu.prompt=RussiaMenu::None;
        },PlainButton,14.);
        button({right,y+292,rw,46},buy?"Купить и прибыть":
               prompt==RussiaMenu::ReplaceWalk?"Сменить маршрут":"Прервать поход",CheckIcon,
               [this,to,name,mode,km,cost,prompt,start,persist]{
            life.travelMenu.prompt=RussiaMenu::None;
            auto& route=life.journey;
            if (prompt==RussiaMenu::CancelWalk) {
                route.cancel();
                persist("Поход прерван");
            } else if (prompt==RussiaMenu::ReplaceWalk) {
                start();
            } else if (route.buy(to,mode,life.pocket)) {
                SDL_Log("DV170_CITY_TRAVEL arrived=%s mode=%d km=%.0f fare=%d",name.c_str(),mode,km,cost);
                persist("Прибытие • "+name+"  •  "+life.rub(cost));
            } else {
                life.message("Не удалось купить билет",real);
            }
        },GoldButton,15.);
        return;
    }

    if (walking) {
        auto step = [this,name,persist](int distance) {
            finishSearch(life);
            if (!life.journey.advance(distance)) return;
            if (!life.journey.walking()) persist("Поход завершён • "+name);
            else persist("Пройдено ещё "+to_string(distance)+" км");
        };
        const double bw = (rw-62)*.5;
        button({right,y+146,bw,49},"Пешком +5 км",WalkIcon,[step]{step(5);},TealButton,14.);
        button({right+bw+8,y+146,bw,49},km-trip.walked<=100.?"До финиша":"+100 км",
               ArrowIcon,[step]{step(100);},TealButton,14.);
        button({end-46,y+146,46,49},"",CrossIcon,[this]{
            finishSearch(life);
            life.travelMenu.prompt=RussiaMenu::CancelWalk;
        },PlainButton);
    } else {
        button({right,y+146,rw,49},trip.walking()?"Сменить пеший маршрут":"Начать пеший путь",WalkIcon,
               [this,start]{
            finishSearch(life);
            if (life.journey.walking()) life.travelMenu.prompt=RussiaMenu::ReplaceWalk;
            else start();
        },ChosenButton,15.);
    }
    c.label("Билет",right,y+228,18.,ink,true);
    int minutes = int(round(60.*km/speedKmh[mode]));
    c.label(fmt("В пути %d ч %02d мин",minutes/60,minutes%60),end,y+228,14.,faint,true,Right);
    const double cell = (rw+8)/3;
    for (int m=0;m<3;++m) {
        button({right+m*cell,y+249,cell-8,45},travelModes[m],travelIcons[m],[this,m]{
            finishSearch(life);
            life.travelMenu.mode=m;
        },mode==m?InkButton:PlainButton,13.5);
    }
    const bool afford = l.pocket>=cost;
    c.label(afford?"Стоимость":"Не хватает",right,y+320,15.,afford?faint:ember,true);
    c.label(l.rub(afford?cost:cost-l.pocket),end,y+320,17.,afford?teal:ember,true,Right);
    button({right,y+346,rw,50},afford?"Купить билет":"Билет за "+l.rub(cost),ArrowIcon,[this,cost]{
        finishSearch(life);
        if (life.pocket<cost) life.message("Недостаточно денег для билета",real);
        else life.travelMenu.prompt=RussiaMenu::BuyTicket;
    },afford?GoldButton:PlainButton,16.);
}
}
#endif
