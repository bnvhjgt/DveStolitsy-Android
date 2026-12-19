import json
from pathlib import Path
lat,lon=55.7520,37.6175
roads=[]
for i in range(5):
 y=-200+i*100
 roads.append({"coords":[[lon+x/63000,lat+y/111320] for x in range(-200,201,50)]})
for i in range(5):
 x=-200+i*100
 roads.append({"coords":[[lon+x/63000,lat+y/111320] for y in range(-200,201,50)]})
p=Path(__file__).parent/'data'/'roads_data.json'
p.write_text(json.dumps({"roads":roads},indent=2),encoding='utf-8')
print('Roads:',len(roads),'intersections:',25)