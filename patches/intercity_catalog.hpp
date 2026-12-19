#pragma once
#include <array>
#include <string_view>
#include <cstdint>
namespace dv::intercity {
enum class Mode { Bus, LocalRail, ExpressRail, LongRail };
struct Link {std::string_view from,to;int km;Mode mode;bool international;};
inline constexpr std::array<Link,18> links{{
{"Москва","Тверь",180,Mode::Bus,false},
{"Москва","Тула",190,Mode::Bus,false},
{"Москва","Санкт-Петербург",700,Mode::Bus,false},
{"Москва","Минск",720,Mode::Bus,true},
{"Минск","Варшава",550,Mode::Bus,true},
{"Варшава","Берлин",570,Mode::Bus,true},
{"Берлин","Париж",1050,Mode::Bus,true},
{"Париж","Брюссель",310,Mode::Bus,true},
{"Москва","Тверь",170,Mode::LocalRail,false},
{"Москва","Тула",190,Mode::LocalRail,false},
{"Москва","Санкт-Петербург",650,Mode::ExpressRail,false},
{"Москва","Казань",800,Mode::LongRail,false},
{"Москва","Минск",750,Mode::LongRail,true},
{"Минск","Варшава",550,Mode::LongRail,true},
{"Варшава","Берлин",600,Mode::LongRail,true},
{"Берлин","Париж",1050,Mode::LongRail,true},
{"Москва","Новосибирск",3300,Mode::LongRail,false},
{"Новосибирск","Иркутск",1850,Mode::LongRail,false}
}};
struct FareClass {std::string_view name;int multiplierPercent;Mode mode;bool internationalAllowed;};
inline constexpr std::array<FareClass,10> classes{{
{"Автобус Эконом",100,Mode::Bus,true},
{"Автобус Комфорт",160,Mode::Bus,true},
{"Автобус Люкс",300,Mode::Bus,true},
{"Автобус Люкс-Премиум",550,Mode::Bus,true},
{"Электричка",100,Mode::LocalRail,false},
{"Электричка Экспресс",150,Mode::LocalRail,false},
{"Сапсан Эконом",100,Mode::ExpressRail,false},
{"Поезд Плацкарт",140,Mode::LongRail,false},
{"Поезд Купе",220,Mode::LongRail,true},
{"Поезд СВ",400,Mode::LongRail,true}
}};
inline constexpr const Link* find(std::string_view from,std::string_view to,Mode mode){
 for(const auto& r:links)
  if(r.mode==mode && ((r.from==from&&r.to==to)||(r.to==from&&r.from==to)))return &r;
 return nullptr;
}
inline constexpr int quote(const Link* route,const FareClass& fare){
 if(!route||route->mode!=fare.mode||fare.multiplierPercent<=0)return -1;
 if(route->international&&!fare.internationalAllowed)return -1;
 const int base=route->mode==Mode::Bus?250:route->mode==Mode::LocalRail?150:route->mode==Mode::ExpressRail?500:250;
 const std::int64_t result=std::int64_t(route->km)*base*fare.multiplierPercent/10000;
 return result>2000000000?-1:int(result);
}
inline constexpr bool eligible(const Link* route,bool hasPassport,bool hasForeignPassport){
 return route&&hasPassport&&(!route->international||hasForeignPassport);
}
}