extends Node3D

const LAT := 55.7520
const LON := 37.6175
var player: CharacterBody3D
var cars: Array[Node3D] = []
var paths: Array[PackedVector3Array] = []
var time_of_day := 0.5
var info: Label

func _ready() -> void:
 player = $Player
 _box(Vector3(0,-0.5,0),Vector3(450,1,450),Color(0.28,0.38,0.30),true)
 for n in range(-2,3):
  _box(Vector3(n*100,0.02,0),Vector3(9,0.05,400),Color(0.16,0.17,0.19),false)
  _box(Vector3(0,0.02,n*100),Vector3(400,0.05,9),Color(0.16,0.17,0.19),false)
 for x in range(-2,2):
  for z in range(-2,2):
   if x == 0 and z == 0: continue
   var h := float(9 + ((x*x+z*z)*7)%18)
   _box(Vector3(x*100+50,h*0.5,z*100+50),Vector3(25,h,30),Color(0.55,0.58,0.65),true)
 _box(Vector3(25,3,-18),Vector3(22,6,16),Color(0.08,0.54,0.28),true)
 _roads()
 _ui()

func _box(pos: Vector3,size: Vector3,color: Color,collide: bool) -> void:
 var root := StaticBody3D.new()
 root.position=pos
 var mesh := MeshInstance3D.new()
 var box := BoxMesh.new()
 box.size=size
 mesh.mesh=box
 var mat := StandardMaterial3D.new()
 mat.albedo_color=color
 mesh.material_override=mat
 root.add_child(mesh)
 if collide:
  var shape := CollisionShape3D.new()
  var b := BoxShape3D.new()
  b.size=size
  shape.shape=b
  root.add_child(shape)
 add_child(root)

func _roads() -> void:
 for n in range(-2,3):
  var horizontal := PackedVector3Array()
  var vertical := PackedVector3Array()
  for i in range(-2,3):
   horizontal.append(Vector3(i*100,0.3,-n*100))
   vertical.append(Vector3(n*100,0.3,-i*100))
  paths.append(horizontal)
  paths.append(vertical)
 for i in 30:
  var car := Node3D.new()
  var mesh := MeshInstance3D.new()
  var box := BoxMesh.new()
  box.size=Vector3(1.8,1.4,4.2)
  mesh.mesh=box
  mesh.position.y=0.7
  var mat := StandardMaterial3D.new()
  mat.albedo_color=Color.from_hsv(float(i%13)/13.0,0.6,0.8)
  mesh.material_override=mat
  car.add_child(mesh)
  add_child(car)
  cars.append(car)
 print("[TRAFFIC] cars=%d roads=%d" % [cars.size(),paths.size()])

func _ui() -> void:
 var layer := CanvasLayer.new()
 add_child(layer)
 info=Label.new()
 info.position=Vector2(16,16)
 layer.add_child(info)
 var buttons := [["◀",Vector2(-1,0),Vector2(25,590)],["▶",Vector2(1,0),Vector2(105,590)],["▲",Vector2(0,-1),Vector2(65,515)],["▼",Vector2(0,1),Vector2(65,665)]]
 for item in buttons:
  var btn := Button.new()
  btn.text=item[0]
  btn.position=item[2]
  btn.custom_minimum_size=Vector2(65,65)
  btn.button_down.connect(func(): player.move_touch=item[1])
  btn.button_up.connect(func(): player.move_touch=Vector2.ZERO)
  layer.add_child(btn)

func _process(delta: float) -> void:
 time_of_day=fposmod(time_of_day+delta/600.0,1.0)
 var sun_angle := (time_of_day-0.25)*TAU
 $Sun.rotation.x=-sin(sun_angle)*1.1
 $Sun.light_energy=maxf(0.1,sin(sun_angle)*1.5)
 for i in cars.size():
  var path: PackedVector3Array=paths[i%paths.size()]
  var distance := fposmod(float(Time.get_ticks_msec())*0.001*(5.0+float(i%5))+float(i*37),800.0)
  var segment := mini(int(distance/100.0),7)
  var t := fposmod(distance,100.0)/100.0
  var a := path[segment] if segment<4 else path[8-segment]
  var b := path[segment+1] if segment<4 else path[7-segment]
  cars[i].position=a.lerp(b,t)
 if Engine.get_process_frames()%20==0:
  info.text="Две столицы 3D | Москва\n30 машин | FPS: %d" % Engine.get_frames_per_second()
