"""Integrate the travel passport into the native 1.6.1 tree after the life patches."""
from pathlib import Path
from shutil import copyfile

src = Path("src")
patches = Path(__file__).parent


def edit(file, old, new):
    path = src / file
    text = path.read_text()
    if text.count(old) != 1:
        raise SystemExit(f"CITY_UI_ANCHOR {path}: {old[:64]!r}")
    path.write_text(text.replace(old, new))


for name in ("russia_cities.hpp", "russia_journey.hpp", "russia_screen.cpp"):
    copyfile(patches / name, src / name)

edit("life.hpp", '#include "base.hpp"', '#include "base.hpp"\n#include "russia_journey.hpp"')
edit("life.hpp", "HousingTab,ServiceTab,ConcertTab};",
     "HousingTab,ServiceTab,ConcertTab,RussiaCitiesTab};")
edit("life.hpp", "    HousingSystem housing;", """    HousingSystem housing;
    RussiaJourney journey;
    RussiaMenu travelMenu;""")
edit("life.cpp", "void Life::encode(ostream& out)const{", """void Life::encode(ostream& out)const{
    journey.encode(out);""")
edit("life.cpp", "bool Life::decode(const string& data,int districts,int stops){",
     """bool Life::decode(const string& data,int districts,int stops){
    if(!journey.decode(data))return false;""")

edit("game.hpp", "    void lifeScreen();", """    void lifeScreen();
    void focusRussiaCity(int id);
    void russiaScreen(double x,double y,double span,string& footer);""")
edit("menus.cpp", 'gameVersion="1.6.1";', 'gameVersion="1.7.0-preview";')
edit("menus.cpp", '    button({21,135,173,44},"Карта ЦФО",MapIcon,[this]{openLife(RegionTab);},GlassButton,15.);',
     '''    button({21,135,173,44},"Карта ЦФО",MapIcon,[this]{openLife(RegionTab);},GlassButton,15.);
    button({w-194,235,173,44},"Города России",MapIcon,[this]{openLife(RussiaCitiesTab);},GoldButton,14.);''')
edit("daily.cpp", "        button({x0+12,y0+73+i*39.0,174,36.},",
     "        button({x0+12,y0+72+i*36.0,174,34.},")
edit("daily.cpp", '    if(l.tab==ConcertTab)title="Концерты";',
     '''    if(l.tab==ConcertTab)title="Концерты";
    button({x0+12,y0+72+11*36.,174,34.},"Города России",MapIcon,
        [this]{openLife(RussiaCitiesTab);},l.tab==RussiaCitiesTab?GoldButton:GlassButton,14.3);
    if(l.tab==RussiaCitiesTab)title="Города России";''')
edit("daily.cpp", "    }else if(l.tab==ServiceTab){", """    }else if(l.tab==RussiaCitiesTab){
        russiaScreen(x,y,span,footer);
    }else if(l.tab==ServiceTab){""")

# Reuse the game's text input, including Cyrillic backspace and Android IME events.
edit("life.cpp", "    if(section==CityTab || section==RegionTab){",
     """    if(section==RussiaCitiesTab){
        focusRussiaCity(life.journey.walking()?life.journey.destination:life.journey.city);
    }else if(section==CityTab || section==RegionTab){""")
edit("life.cpp", "    if(l.tab==RegionTab){", """    if(l.tab==RussiaCitiesTab){
        l.travelMenu.prompt=RussiaMenu::None;
        for(int i=0;i<russiaCityCount;++i){
            if(query.empty() || fold(russiaCities[i].name).find(query)!=string::npos)
                l.results.push_back(i);
        }
    }else if(l.tab==RegionTab){""")
print("RUSSIA_PASSPORT_PATCHED")
