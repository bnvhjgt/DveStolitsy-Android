from pathlib import Path
p=Path('src/tickets.cpp')
s=p.read_text()
old='''    if(type==Bus && guide.localBus>=0){
        double n=(w1-7)/2;
        for(int j=0;j<2;j++){
            int i=j?guide.localBus:0;
            auto title=j?"Все остановки":"Междугородний";
            string label=string(title)+" · "+to_string(guide.routes[i].stops.size());
            button({x+j*(n+7),body,n,32.},label,NoIcon,[this,i]{'''
new='''    if(type==Bus && guide.localBus>=0){
        int expressLine=-1;
        for(int k=0;k<int(guide.routes.size());++k)
            if(guide.routes[k].type==Bus && guide.routes[k].ref=="М-10Э"){
                expressLine=k;break;
            }
        const int choices=expressLine>=0?3:2;
        const double n=(w1-7.*(choices-1))/choices;
        for(int j=0;j<choices;j++){
            int i=j==0?0:j==1?guide.localBus:expressLine;
            auto title=j==0?"Межгород":j==1?"Все остановки":"Экспресс М-10";
            string label=string(title)+" · "+to_string(guide.routes[i].stops.size());
            button({x+j*(n+7),body,n,32.},label,NoIcon,[this,i]{'''
if new in s:
    print('ALREADY src/tickets.cpp')
elif s.count(old)!=1:
    raise SystemExit('PATCH_MISMATCH bus UI '+str(s.count(old)))
else:
    p.write_text(s.replace(old,new))
    print('PATCHED src/tickets.cpp: visible express bus route button')
