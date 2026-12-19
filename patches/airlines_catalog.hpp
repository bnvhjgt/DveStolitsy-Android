#pragma once
#include <array>
#include <string_view>
namespace dv::aviation {
struct Carrier {std::string_view name,country,hub,fleet;int farePercent;bool international;};
inline constexpr std::array<Carrier,22> carriers{{
{"Аэрофлот","RU","SVO","A320 / A350 / B777",130,true},
{"S7 Airlines","RU","DME","A320 / A321 / B737",110,true},
{"Победа","RU","VKO","B737-800",55,false},
{"Россия","RU","LED","SSJ-100 / B737 / B777",105,true},
{"Уральские авиалинии","RU","SVX","A319 / A320 / A321",85,true},
{"UTair","RU","VKO","B737 / ATR-72",80,false},
{"Nordwind","RU","SVO","A321 / B737 / B777",85,true},
{"Smartavia","RU","ARH","B737-700 / B737-800",70,false},
{"Red Wings","RU","DME","SSJ-100 / A321",75,true},
{"Ямал","RU","SLY","SSJ-100 / A320",90,false},
{"Аврора","RU","VVO","SSJ-100 / A319 / DHC-8",95,true},
{"Turkish Airlines","TR","IST","A320 / A350 / B777",100,true},
{"Emirates","AE","DXB","A380 / B777",150,true},
{"Qatar Airways","QA","DOH","A350 / B777",145,true},
{"Etihad Airways","AE","AUH","A350 / B787",140,true},
{"Lufthansa","DE","FRA","A320 / A350 / B747-8",140,true},
{"Air France","FR","CDG","A320 / A350 / B777",135,true},
{"British Airways","GB","LHR","A320 / A350 / B787",140,true},
{"KLM","NL","AMS","B737 / B787 / A330",135,true},
{"Air China","CN","PEK","A320 / A350 / B777",120,true},
{"Belavia","BY","MSQ","B737 / E195",70,true},
{"Delta Air Lines","US","ATL","A320 / A350 / B767",130,true}
}};
struct Airframe {std::string_view name;int seats,rangeKm,speedKmh;};
inline constexpr std::array<Airframe,20> airframes{{
{"SSJ-100",98,4500,830},{"MC-21",163,6000,870},{"A319",140,6900,840},
{"A320",180,6100,840},{"A320neo",180,6500,840},{"A321",220,7400,840},
{"B737-500",132,4400,800},{"B737-700",149,6000,830},
{"B737-800",189,5400,840},{"B737-900",220,5900,840},
{"E195",124,4500,870},{"ATR-72",72,1500,510},{"DHC-8",90,1900,667},
{"A330",290,13400,870},{"A350",350,15000,900},{"B767",270,11000,850},
{"B777",400,15000,900},{"B787",300,14000,900},
{"B747-8",467,14300,917},{"A380",555,15000,900}
}};
inline constexpr int quoteRub(int distanceKm,int farePercent,int classPercent=100){
 if(distanceKm<=0||farePercent<=0||classPercent<=0)return -1;
 const long long value=(long long)distanceKm*45*farePercent*classPercent/100000;
 return value>2000000000?-1:static_cast<int>(value);
}
inline constexpr bool canFly(const Airframe& a,int distanceKm){
 return distanceKm>0 && (long long)distanceKm*100<=(long long)a.rangeKm*85;
}
}