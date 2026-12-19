extends Node3D

var graph: RoadGraph
var edge_index := -1
var reversed := false
var distance := 0.0
var speed := 7.0
var _yaw := 0.0

func setup_in_graph(g: RoadGraph, edge: int, velocity_mps: float, fraction: float) -> void:
 graph=g
 edge_index=edge
 speed=velocity_mps
 var length: float = graph.edges[edge]["length"]
 distance=clampf(fraction,0.0,0.999)*length
 _place(1.0)

func _process(delta: float) -> void:
 if graph == null or edge_index < 0: return
 var remaining := speed*minf(delta,0.1)
 var hops := 0
 while remaining > 0.0 and hops < 8:
  var edge: Dictionary = graph.edges[edge_index]
  var length: float = edge["length"]
  var advance := minf(remaining,length-distance)
  distance += advance
  remaining -= advance
  if distance >= length-0.0001:
   var arrived: int = edge["from"] if reversed else edge["to"]
   var start: int = edge["to"] if reversed else edge["from"]
   var direction := (graph.nodes[arrived]-graph.nodes[start]).normalized()
   var next: Dictionary = graph.choose(edge_index,arrived,direction)
   edge_index=next["edge"]
   reversed=next["reverse"]
   distance=0.0
   hops+=1
 _place(delta)

func _place(delta: float) -> void:
 var edge: Dictionary = graph.edges[edge_index]
 var start: int = edge["to"] if reversed else edge["from"]
 var finish: int = edge["from"] if reversed else edge["to"]
 var a: Vector3 = graph.nodes[start]
 var b: Vector3 = graph.nodes[finish]
 var t := clampf(distance / maxf(edge["length"],0.001),0.0,1.0)
 global_position=a.lerp(b,t)
 var dir := b-a
 if dir.length_squared()>0.001 and dir.is_finite() and global_position.is_finite():
  var target := atan2(dir.x,dir.z)
  _yaw=lerp_angle(_yaw,target,clampf(delta*7.0,0.0,1.0))
  rotation.y=_yaw