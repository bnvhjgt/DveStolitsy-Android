extends RefCounted
class_name RoadGraph

var nodes: PackedVector3Array = PackedVector3Array()
var edges: Array[Dictionary] = []
var adjacency: Dictionary = {}
const EPS := 0.12

func build(roads: Array) -> void:
 nodes.clear()
 edges.clear()
 adjacency.clear()
 var intersections: Array[Vector3] = []
 for i in roads.size():
  for j in range(i + 1, roads.size()):
   var a: PackedVector3Array = roads[i]
   var b: PackedVector3Array = roads[j]
   for ai in range(a.size()-1):
    for bi in range(b.size()-1):
     var p: Variant = _intersection(a[ai],a[ai+1],b[bi],b[bi+1])
     if p is Vector3:
      intersections.append(p)
 for road in roads:
  var augmented: PackedVector3Array = PackedVector3Array()
  augmented.append(road[0])
  for i in range(road.size()-1):
   var a: Vector3 = road[i]
   var b: Vector3 = road[i+1]
   var inserts: Array[Dictionary] = []
   var ab := b-a
   var denom := ab.length_squared()
   if denom > EPS * EPS:
    for p in intersections:
     var t := (p-a).dot(ab)/denom
     if t > 0.001 and t < 0.999 and (a+ab*t).distance_to(p)<EPS:
      inserts.append({"t":t,"point":a+ab*t})
   inserts.sort_custom(func(x: Dictionary,y: Dictionary) -> bool: return x["t"] < y["t"])
   for item in inserts:
    if augmented[augmented.size()-1].distance_to(item["point"])>EPS: augmented.append(item["point"])
   if augmented[augmented.size()-1].distance_to(b)>EPS: augmented.append(b)
  # Keep corners and intersections, drop redundant collinear sample points.
  var reduced := PackedVector3Array()
  reduced.append(augmented[0])
  for i in range(1,augmented.size()-1):
   var prev: Vector3 = augmented[i-1]
   var cur: Vector3 = augmented[i]
   var nxt: Vector3 = augmented[i+1]
   var d1 := Vector2(cur.x-prev.x,cur.z-prev.z)
   var d2 := Vector2(nxt.x-cur.x,nxt.z-cur.z)
   var turn := absf(d1.cross(d2)) > 0.02
   var junction := false
   for crossing in intersections:
    if crossing.distance_to(cur)<EPS:
     junction=true
     break
   if turn or junction: reduced.append(cur)
  reduced.append(augmented[augmented.size()-1])
  for i in range(reduced.size()-1):
   _add_edge(reduced[i],reduced[i+1])
 print("[GRAPH] intersections=%d nodes=%d edges=%d" % [intersections.size(),nodes.size(),edges.size()])

func _intersection(a: Vector3,b: Vector3,c: Vector3,d: Vector3) -> Variant:
 var r := Vector2(b.x-a.x,b.z-a.z)
 var s := Vector2(d.x-c.x,d.z-c.z)
 var den := r.cross(s)
 if absf(den)<0.0001: return null
 var q := Vector2(c.x-a.x,c.z-a.z)
 var t := q.cross(s)/den
 var u := q.cross(r)/den
 if t < -0.00001 or t > 1.00001 or u < -0.00001 or u > 1.00001: return null
 return a.lerp(b,clampf(t,0.0,1.0))

func _node(p: Vector3) -> int:
 for i in nodes.size():
  if nodes[i].distance_to(p)<EPS: return i
 nodes.append(p)
 return nodes.size()-1

func _add_edge(a: Vector3,b: Vector3) -> void:
 var length := a.distance_to(b)
 if length < EPS: return
 var from_id := _node(a)
 var to_id := _node(b)
 var idx := edges.size()
 edges.append({"from":from_id,"to":to_id,"length":length})
 if not adjacency.has(from_id): adjacency[from_id]=[]
 if not adjacency.has(to_id): adjacency[to_id]=[]
 adjacency[from_id].append(idx)
 adjacency[to_id].append(idx)

func choose(current: int, at: int, incoming: Vector3) -> Dictionary:
 var best := -1
 var best_rev := false
 var best_score := -2.0
 for idx in adjacency.get(at,[]):
  if idx == current: continue
  var e: Dictionary = edges[idx]
  var rev: bool = e["to"] == at
  var next_node: int = e["from"] if rev else e["to"]
  var direction := (nodes[next_node]-nodes[at]).normalized()
  var score := incoming.dot(direction) + randf_range(-0.22,0.22)
  if score > best_score:
   best_score=score
   best=idx
   best_rev=rev
 if best == -1: return {"edge":current,"reverse":edges[current]["to"] == at}
 return {"edge":best,"reverse":best_rev}