from pathlib import Path
p=Path('src/atlas.cpp')
s=p.read_text()
old='''        routes.push_back(std::move(bus));
    }
    streets=s.read<u32>();'''
new='''        routes.push_back(std::move(bus));
        // Express coach uses existing M-10 3D road geometry and actual
        // roadside towns. This is a real drivable service, not a map teleport.
        // Append after the local service so old saved route indices are stable.
        if(roadside.size()>=4){
            Route express;
            express.type=Bus;
            express.ref="М-10Э";
            express.title="Междугородний экспресс Москва — Петербург";
            express.color=Color(0x236ba5);
            express.points=routes.front().points;
            const size_t last=roadside.size()-1;
            for(size_t j=0;j<roadside.size();++j){
                if(j!=0 && j!=last && j%6!=0)continue;
                const auto& stop=roadside[j];
                if(!express.stops.empty() && stop.d<=express.stops.back().d)continue;
                express.stops.push_back({stop.d,places[stop.town].name,{}});
            }
            if(express.stops.size()>=2 &&
               express.stops.front().d==0 &&
               express.stops.back().d==routes[0].length()){
                express.prepare();
                const int routeId=int(routes.size());
                for(int j=0;j<int(express.stops.size());++j)
                    stations.push_back({express.stops[j].loc,routeId,j});
                routes.push_back(std::move(express));
            }
        }
    }
    streets=s.read<u32>();'''
if s.count(old)!=1:raise SystemExit(f'PATCH_MISMATCH {s.count(old)}')
p.write_text(s.replace(old,new))
print('PATCHED src/atlas.cpp: mapped M10 express bus service')
