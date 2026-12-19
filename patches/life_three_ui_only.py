"""Three visible title-menu buttons and dedicated native life screens. No economy changes."""
from pathlib import Path

def change(path,old,new):
    p=Path(path);s=p.read_text()
    if s.count(old)!=1:raise SystemExit(f'UI3_ANCHOR_MISMATCH {path} {s.count(old)}')
    p.write_text(s.replace(old,new))
    print('UI3_PATCHED',path)

change('src/life.hpp',
       'WorkTask,Market,HousingTab};',
       'WorkTask,Market,HousingTab,ServiceTab,ConcertTab};')
change('src/menus.cpp',
       '''    button({21,78,173,48},"Моя жизнь",HomeIcon,[this]{openLife();},GoldButton,16.3);''',
       '''    button({21,78,173,48},"Моя жизнь",HomeIcon,[this]{openLife();},GoldButton,16.3);
    // Direct entry points in the actual Android title menu.
    button({w-194,78,173,44},"Жильё",HomeIcon,[this]{openLife(HousingTab);},GoldButton,15.);
    button({w-194,130,173,44},"Служба",AlbumIcon,[this]{openLife(ServiceTab);},GlassButton,15.);
    button({w-194,182,173,44},"Концерты",AudioIcon,[this]{openLife(ConcertTab);},GlassButton,15.);''')
change('src/daily.cpp',
       '''    if(l.tab==HousingTab)title="Аренда жилья";''',
       '''    if(l.tab==HousingTab)title="Аренда жилья";
    if(l.tab==ServiceTab)title="Гражданская служба";
    if(l.tab==ConcertTab)title="Концерты";''')
change('src/daily.cpp',
       '''    }else if(l.tab==HousingTab){
        txt("Выберите жильё • оплата за 30 игровых дней",6,17.);''',
       '''    }else if(l.tab==ServiceTab){
        txt("Гражданская служба",12,19.);
        txt(l.service.serving?
            "Служба начата • дней: "+to_string(l.service.daysServed):
            "Можно поступить на гражданскую службу",72,16.);
        button(row(0,2,145,52),"Начать службу",AlbumIcon,act(22),GoldButton,16.);
        footer="Начало службы меняет статус персонажа. Прогресс сохраняется.";
    }else if(l.tab==ConcertTab){
        txt("Городской концерт",12,19.);
        txt("Билет: "+l.rub(1200),70,17.);
        txt("Посещений: "+to_string(l.concerts.visits),113,16.);
        button(row(0,2,175,52),"Посетить концерт",AudioIcon,act(23),GoldButton,16.);
        footer="Посещение концерта повышает настроение персонажа.";
    }else if(l.tab==HousingTab){
        txt("Выберите жильё • оплата за 30 игровых дней",6,17.);''')
