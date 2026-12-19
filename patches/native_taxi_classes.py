from pathlib import Path
p=Path('src/overseas.cpp')
s=p.read_text()
old='''    int fare=155+int((pos-chosen.p).len()*.046);
    c.label(chosen.title,x,list.b()-123.,15.8,ink,true,Left,span);'''
new='''    // Native taxi classes, ported from the life-simulation module.
    // A passenger pays for a ride; earnings belong to a driver, not the rider.
    static int taxiTier=0;
    static const char* taxiNames[]={"Эконом","Комфорт","Бизнес","Премиум"};
    static constexpr int taxiBase[]={100,150,250,400};
    static constexpr int taxiPerKm[]={25,40,70,120};
    const double tripKm=(pos-chosen.p).len()*.001;
    int fare=taxiBase[taxiTier]+int(tripKm*taxiPerKm[taxiTier]+.5);
    c.label(chosen.title,x,list.b()-123.,15.8,ink,true,Left,span);'''
if s.count(old)!=1:raise SystemExit('PATCH_MISMATCH taxi fare '+str(s.count(old)))
s=s.replace(old,new)
old='''    button({x+span*.43+10.,list.b()-72.,span*.57-10.,51.},"Такси  ·  "+life.rub(fare),CarIcon,[this,fare]{'''
new='''    button({x+span*.43+6.,list.b()-72.,span*.24-6.,51.},taxiNames[taxiTier],SwapIcon,[]{
        taxiTier=(taxiTier+1)%4;
    },PlainButton,11.5);
    button({x+span*.67+8.,list.b()-72.,span*.33-8.,51.},"Такси · "+life.rub(fare),CarIcon,[this,fare]{'''
if s.count(old)!=1:raise SystemExit('PATCH_MISMATCH taxi UI '+str(s.count(old)))
s=s.replace(old,new)
p.write_text(s)
print('PATCHED src/overseas.cpp: four real taxi fare classes, charged on arrival')
