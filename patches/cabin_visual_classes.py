"""Class-dependent 3D upholstery, partitions and furniture; no fares modified."""
from pathlib import Path
def edit(path,old,new):
 p=Path(path);s=p.read_text()
 if s.count(old)!=1:raise SystemExit(f'CABIN_VISUAL_ANCHOR {path} {s.count(old)}')
 p.write_text(s.replace(old,new))
 print('CABIN_VISUAL_PATCHED',path)
edit('src/coach.cpp',
'''    const Canvas& font;
    void box(double x,double z,double y,double w,double d,double h,Color c,int mat=Flat){''',
'''    const Canvas& font;
    int visualClass=0;
    void box(double x,double z,double y,double w,double d,double h,Color c,int mat=Flat){''')
edit('src/coach.cpp',
'''            Color tone=index==4?orange:cloths[(index*3+i+(side>0?1:0)+(face>0?3:0))%8];''',
'''            Color tone=visualClass==2?Color(0xd9b977):visualClass==1?Color(0x4c9068):Color(0x4773b1);''')
edit('src/coach.cpp',
'''        double aisle=.334*side;
        grip(aisle,z-.045*face,side);''',
'''        if(visualClass==2){
            // Luxury: pale upholstery, a broad side table and privacy screen.
            box(.91*side,z-.18*face,.65,.38,.42,.07,0xd7bb85);
            box(.91*side,z-.18*face,.42,.08,.35,.48,0xe6d8b5);
            box(1.31*side,z+.57*face,1.17,.045,.09,1.68,0xf0e5d1);
        }else if(visualClass==1){
            // Comfort: visible headrest and extra trim at every row.
            box(.9*side,z+.36*face,1.32,.81,.14,.12,0x4c9068);
        }
        double aisle=.334*side;
        grip(aisle,z-.045*face,side);''')
edit('src/coach.cpp',
'''        box(0,0,-.117,2.998,len+.16,.115,dark);''',
'''        box(0,0,-.117,2.998,len+.16,.115,dark);
        if(visualClass==2)box(0,0,-.052,2.88,len,.018,0xe9ddbb);
        if(visualClass==1)box(0,0,-.052,2.88,len,.018,0x56756a);''')
edit('src/coach.cpp',
'''        Interior train{shell,ui()};
        train.hull();''',
'''        Interior train{shell,ui()};
        train.visualClass=clamp(ticket.travelClass,0,2);
        train.hull();''')
edit('src/coach.cpp',
'''    if(!coach.geom.id){
        Mesh shell;''',
'''    const int desiredVisualClass=clamp(ticket.travelClass,0,2);
    static int renderedVisualClass=-1;
    if(renderedVisualClass!=desiredVisualClass){
        coach.geom.release();
        renderedVisualClass=desiredVisualClass;
    }
    if(!coach.geom.id){
        Mesh shell;''')
edit('src/aircabin.cpp',
'''    Color cover=a.shortBody?Color(0x5a6475):Color(0x274166),trim=a.shortBody?Color(0xbc2f3e):orange;''',
'''    const int cabinClass=clamp(t.travelClass,0,2);
    Color cover=cabinClass==2?Color(0xc8a86a):cabinClass==1?Color(0x39866a):
        (a.shortBody?Color(0x5a6475):Color(0x274166));
    Color trim=cabinClass==2?Color(0xe9d9b4):cabinClass==1?Color(0xb3d7bd):
        (a.shortBody?Color(0xbc2f3e):orange);''')
edit('src/aircabin.cpp',
'''        c(.345,-.015,.458,.118,.541,seat);''',
'''        if(cabinClass==2 && col!=a.firstColumn() && col!=5)continue;
        c(.345,-.015,cabinClass==2?.57:.458,.118,.541,seat);
        if(cabinClass>=1){
            // Business and comfort receive visible armrest/side table.
            c(.54,-.22,cabinClass==2?.42:.25,.09,.27,trim);
            c(.37,-.22,.06,.31,.06,0x8b7b6a);
        }''')
