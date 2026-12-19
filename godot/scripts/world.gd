extends Node3D

const BUILDINGS_PATH := "res://data/city_data.json"
const REFERENCE_LAT := 55.7520
const REFERENCE_LON := 37.6175
const METERS_PER_DEGREE_LAT := 111320.0
const METERS_PER_DEGREE_LON := 63000.0
const MAX_BUILDINGS := 250
var bank_balance: int = 0
var cash: int = 12000
var card_issued: bool = false
var paid_utilities: int = 0
const SAVE_PATH := "user://bank_save.json"
var _facade_materials: Array[ShaderMaterial] = []
func set_window_lighting(ratio: float) -> void:
	for material in _facade_materials:
		material.set_shader_parameter("lit_ratio", ratio)

func _ready() -> void:
	load_save()
	spawn_box(Vector3(0, -0.5, 0), Vector3(450, 1, 450), Color(0.25, 0.38, 0.28), true)
	for offset in [-200.0,-100.0,0.0,100.0,200.0]:
		spawn_box(Vector3(offset,0.02,0),Vector3(9,0.04,400),Color(0.17,0.19,0.22),false)
		spawn_box(Vector3(0,0.025,-offset),Vector3(400,0.04,9),Color(0.17,0.19,0.22),false)
	load_city()
	spawn_bank(Vector3(25, 0, -18))

func spawn_box(center: Vector3, size: Vector3, tint: Color, collide: bool = true) -> Node3D:
	var root := StaticBody3D.new()
	root.position = center
	var mesh := MeshInstance3D.new()
	var box := BoxMesh.new()
	box.size = size
	mesh.mesh = box
	var material := StandardMaterial3D.new()
	material.albedo_color = tint
	mesh.material_override = material
	root.add_child(mesh)
	if collide:
		var collision := CollisionShape3D.new()
		var shape := BoxShape3D.new()
		shape.size = size
		collision.shape = shape
		root.add_child(collision)
	add_child(root)
	return root

func load_city() -> void:
	if not FileAccess.file_exists(BUILDINGS_PATH):
		spawn_demo_city()
		return
	var file := FileAccess.open(BUILDINGS_PATH, FileAccess.READ)
	var parsed = JSON.parse_string(file.get_as_text())
	if not (parsed is Dictionary) or not parsed.has("buildings"):
		push_warning("Invalid city_data.json, using demo buildings")
		spawn_demo_city()
		return
	var count := 0
	for building in parsed["buildings"]:
		if count >= MAX_BUILDINGS: break
		if not (building is Dictionary): continue
		var coords = building.get("coords", [])
		if not (coords is Array) or coords.size() < 3: continue
		var poly := PackedVector2Array()
		for coordinate in coords:
			if not (coordinate is Array) or coordinate.size() < 2: continue
			poly.append(Vector2((float(coordinate[0]) - REFERENCE_LON) * METERS_PER_DEGREE_LON, -(float(coordinate[1]) - REFERENCE_LAT) * METERS_PER_DEGREE_LAT))
		if poly.size() < 3: continue
		var center := Vector2.ZERO
		for point in poly: center += point
		center /= float(poly.size())
		if center.length() > 135.0: continue
		var levels := clampi(int(building.get("levels", 3)), 1, 40)
		spawn_footprint(poly, levels * 3.0)
		count += 1
	if count == 0: spawn_demo_city()

func spawn_footprint(poly: PackedVector2Array, height: float) -> void:
	var vertices := PackedVector3Array()
	var indices := Geometry2D.triangulate_polygon(poly)
	if indices.is_empty(): return
	for i in range(0, indices.size(), 3):
		for j in range(3):
			var p := poly[indices[i + j]]
			vertices.append(Vector3(p.x, height, p.y))
	for i in poly.size():
		var a := poly[i]
		var b := poly[(i + 1) % poly.size()]
		vertices.append_array(PackedVector3Array([Vector3(a.x,0,a.y),Vector3(b.x,0,b.y),Vector3(b.x,height,b.y),Vector3(a.x,0,a.y),Vector3(b.x,height,b.y),Vector3(a.x,height,a.y)]))
	var surface := SurfaceTool.new()
	surface.begin(Mesh.PRIMITIVE_TRIANGLES)
	for vertex in vertices: surface.add_vertex(vertex)
	surface.generate_normals()
	var mesh := surface.commit()
	var instance := MeshInstance3D.new()
	instance.mesh = mesh
	var material := ShaderMaterial.new()
	material.shader = load("res://shaders/building_facade.gdshader")
	material.set_shader_parameter("base_color", Color(0.65,0.68,0.71))
	instance.material_override = material
	_facade_materials.append(material)
	add_child(instance)
	# Coarse collision per building to keep physics inexpensive.
	var rect := Rect2(poly[0],Vector2.ZERO)
	for point in poly: rect = rect.expand(point)
	var collision_body := StaticBody3D.new()
	var collision := CollisionShape3D.new()
	var collision_box := BoxShape3D.new()
	collision_box.size = Vector3(maxf(1.0,rect.size.x),height,maxf(1.0,rect.size.y))
	collision.shape = collision_box
	collision_body.position = Vector3(rect.get_center().x,height*0.5,rect.get_center().y)
	collision_body.add_child(collision)
	add_child(collision_body)

func spawn_demo_city() -> void:
	for i in 12:
		for side in [-1,1]:
			var x: float = float(side) * (19.0 + float(i % 3) * 7.0)
			var z := -120.0 + i * 20.0
			if x > 0 and z > -45 and z < -5: continue
			spawn_box(Vector3(x, 7.5 + i % 4 * 2, z),Vector3(10,15 + i % 4 * 4,12),Color(0.55 + float(i%3)*0.05,0.60,0.66))

func spawn_bank(at: Vector3) -> void:
	# Building 24x18m, two storeys. Client hall is accessible via the open front.
	spawn_box(at + Vector3(0,6,0),Vector3(24,0.4,18),Color(0.02,0.55,0.27))
	spawn_box(at + Vector3(0,0.2,0),Vector3(24,0.4,18),Color(0.75,0.78,0.74))
	spawn_box(at + Vector3(-12,3,0),Vector3(0.4,6,18),Color(0.04,0.60,0.30))
	spawn_box(at + Vector3(12,3,0),Vector3(0.4,6,18),Color(0.04,0.60,0.30))
	spawn_box(at + Vector3(0,3,-9),Vector3(24,6,0.4),Color(0.04,0.60,0.30))
	spawn_box(at + Vector3(-8,3,9),Vector3(8,6,0.4),Color(0.04,0.60,0.30))
	spawn_box(at + Vector3(8,3,9),Vector3(8,6,0.4),Color(0.04,0.60,0.30))
	for i in 3:
		spawn_box(at + Vector3(-7+i*6,1,1),Vector3(2.2,2,1.2),Color(0.2,0.3,0.35))
	for i in 2:
		spawn_box(at + Vector3(6,1,-4+i*4),Vector3(1.3,2,1),Color(0.08,0.25,0.21))

func bank_action(action: String) -> String:
	var result := "Неизвестная операция"
	match action:
		"deposit":
			var amount := mini(1000,cash)
			if amount <= 0: return "Нет наличных"
			cash -= amount
			bank_balance += amount
			result = "Внесено %d ₽" % amount
		"withdraw":
			var amount := mini(1000,bank_balance)
			if amount <= 0: return "На счёте недостаточно средств"
			bank_balance -= amount
			cash += amount
			result = "Снято %d ₽" % amount
		"card":
			card_issued = true
			result = "Игровая карта выпущена"
		"utilities":
			if cash + bank_balance < 1500: return "Недостаточно денег"
			var from_account := mini(bank_balance,1500)
			bank_balance -= from_account
			cash -= 1500 - from_account
			paid_utilities += 1500
			result = "Коммунальные услуги оплачены: 1500 ₽"
	save_game()
	return result

func save_game() -> void:
	var file := FileAccess.open(SAVE_PATH, FileAccess.WRITE)
	if file == null:
		push_warning("Unable to save bank data")
		return
	file.store_string(JSON.stringify({"cash":cash,"balance":bank_balance,"card":card_issued,"utilities":paid_utilities}))

func load_save() -> void:
	if not FileAccess.file_exists(SAVE_PATH): return
	var file := FileAccess.open(SAVE_PATH, FileAccess.READ)
	if file == null: return
	var data = JSON.parse_string(file.get_as_text())
	if not (data is Dictionary): return
	cash = clampi(int(data.get("cash",12000)),0,100000000)
	bank_balance = clampi(int(data.get("balance",0)),0,100000000)
	card_issued = bool(data.get("card",false))
	paid_utilities = clampi(int(data.get("utilities",0)),0,100000000)