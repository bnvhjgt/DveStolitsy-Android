from pathlib import Path
p=Path('src/overseas.cpp')
s=p.read_text()
old='''    int fare=155+int((pos-chosen.p).len()*.046);
    c.label(chosen.title,x,list.b()-123.,15.8,ink,true,Left,span);
    c.label("Метка указывает направление по прямой",x,list.b()-96.,13.8,faint);
    button({x,list.b()-72.,span*.43,51},"Пешком",WalkIcon,[this]{'''
new='''    // Four fixed game tariffs adapted from the supplied Russia Life taxi tiers.
    // Existing 3D navigation and arrival logic remain unchanged.
    static int taxiTier=0;
    static const char* tierNames[]={"Эконом","Комфорт","Бизнес","Премиум"};
    static constexpr int baseFare[]={100,150,250,400};
    static constexpr int perKm[]={25,40,70,120};
    const int distanceKm=max(1,int((pos-chosen.p).len()/1000.+.5));
    const int fare=baseFare[taxiTier]+perKm[taxiTier]*distanceKm;
    c.label(chosen.title,x,list.b()-123.,15.8,ink,true,Left,span);
    button({x,list.b()-112.,span,31.},string("Тариф такси: ")+tierNames[taxiTier]+"  ·  сменить",
        CarIcon,[]{taxiTier=(taxiTier+1)%4;},PlainButton,12.6);
    button({x,list.b()-72.,span*.43,51},"Пешком",WalkIcon,[this]{'''
if s.count(old)!=1:raise SystemExit('PATCH_MISMATCH localMap taxi block: '+str(s.count(old)))
p.write_text(s.replace(old,new))
print('PATCHED src/overseas.cpp: taxi fare tiers, real charge, 3D destination')
