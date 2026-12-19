extends Node3D
@export var road_data_path: String = "res://data/roads_data.json"
@export_range(0,60) var car_count: int = 30
const LAT: float = 55.7520
const LON: float = 37.6175
var graph: RoadGraph
var cars: Array[Node3D] = []
func _ready() -> void:
 if not FileAccess.file_exists(road_data_path):
  push_error("[TRAFFIC] Missing "+road_data_path)
  return
 var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(road_data_path))
 if not (parsed is Dictionary):
  push_error("[TRAFFIC] Invalid JSON")
  return
 var roads: Array = []
 for road in parsed.get("roads",[]):
  if not (road is Dictionary): continue
  var pts := PackedVector3Array()
  for c in road.get("coords",[]):
   if c is Array and c.size()>=2:
    pts.append(Vector3((float(c[0])-LON)*63000.0,0.2,-(float(c[1])-LAT)*111320.0))
  if pts.size()>=2: roads.append(pts)
 if roads.is_empty():
  push_error("[TRAFFIC] No valid roads")
  return
 graph=RoadGraph.new()
 graph.build(roads)
 if graph.edges.is_empty(): return
 var car_script: Script = load("res://scripts/car.gd")
 for i in car_count:
  var root := Node3D.new()
  root.set_script(car_script)
  add_child(root)
  var body := MeshInstance3D.new()
  var mesh := BoxMesh.new()
  mesh.size=Vector3(1.8,1.3,4.0)
  body.mesh=mesh
  body.position.y=0.65
  var material := StandardMaterial3D.new()
  material.albedo_color=Color.from_hsv(float(i%13)/13.0,0.5,0.75)
  body.material_override=material
  root.add_child(body)
  root.setup_in_graph(graph,i%graph.edges.size(),5.0+float(i%5),randf_range(0.05,0.95))
  cars.append(root)
 print("[TRAFFIC] cars=%d edges=%d" % [cars.size(),graph.edges.size()])