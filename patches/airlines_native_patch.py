from pathlib import Path
def edit(file,old,new):
 p=Path(file);s=p.read_text()
 if new in s:
  print('ALREADY_APPLIED',file);return
 if s.count(old)!=1:raise SystemExit(f'PATCH_MISMATCH {file}: {s.count(old)}')
 p.write_text(s.replace(old,new));print('PATCHED',file)
edit('src/air.hpp','    bool driven=false,confirm=false,hidden=false,services=false,passOpen=false;',
'    bool driven=false,confirm=false,hidden=false,services=false,passOpen=false;\\n    int catalogIndex=0;'.replace('\\n','\n'))
edit('src/airticket.cpp','#include "style.hpp"','#include "style.hpp"\\n#include "airlines_catalog.hpp"'.replace('\\n','\n'))
edit('src/airticket.cpp','    c.label("Время и цены в игре условные",x,b.b()-25.,13.1,faint,false,Left,w);',
'''    // Browse catalog; only the two original 3D carriers are bookable.
    const auto& carrier=aviation::carriers[size_t(air.catalogIndex)%aviation::carriers.size()];
    c.label("Каталог авиакомпаний (справочно)",x,y+376.,13.5,sea,true,Left,w);
    c.label(string(carrier.name)+"  ·  "+string(carrier.hub),x,y+397.,14.4,ink,true,Left,w);
    button({x,y+416.,w,39.},"Следующая авиакомпания",AircraftIcon,[this]{
        air.catalogIndex=(air.catalogIndex+1)%int(aviation::carriers.size());
    },PlainButton,13.2);
    c.label("Время и цены в игре условные",x,b.b()-25.,13.1,faint,false,Left,w);''')
