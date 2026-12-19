import json,random
from pathlib import Path
random.seed(42)
lat,lon=55.7520,37.6175
centers=[(-150,-150),(-150,50),(-50,-150),(-50,50),(50,-50),(50,150),(150,-150),(150,50)]
b=[]
for x,y in centers:
 c=[[lon+(x+dx)/63000,lat+(y+dy)/111320] for dx,dy in [(-10,-10),(10,-10),(10,10),(-10,10)]]
 b.append({'coords':c,'levels':random.randint(2,9)})
p=Path(__file__).parent/'data'/'city_data.json'
p.write_text(json.dumps({'buildings':b},indent=2),encoding='utf-8')
print('Buildings:',len(b))