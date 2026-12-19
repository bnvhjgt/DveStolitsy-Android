#include "intercity_catalog.hpp"
using namespace dv::intercity;
static_assert(find("Москва","Тверь",Mode::Bus)!=nullptr);
static_assert(find("Тверь","Москва",Mode::Bus)!=nullptr);
static_assert(find("Москва","Берлин",Mode::Bus)==nullptr);
static_assert(find("Москва","Москва",Mode::Bus)==nullptr);
static_assert(quote(find("Москва","Тверь",Mode::Bus),classes[0])==450);
static_assert(quote(find("Москва","Минск",Mode::Bus),classes[0])==1800);
static_assert(quote(find("Москва","Минск",Mode::LongRail),classes[7])==-1);
static_assert(quote(find("Москва","Минск",Mode::LongRail),classes[8])>0);
static_assert(!eligible(find("Москва","Минск",Mode::Bus),true,false));
static_assert(eligible(find("Москва","Минск",Mode::Bus),true,true));
static_assert(eligible(find("Москва","Тверь",Mode::Bus),true,false));
int main(){return 0;}
