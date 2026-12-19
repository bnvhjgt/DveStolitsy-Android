extends CharacterBody3D

@export var walk_speed: float = 5.0
@export var run_speed: float = 8.0
@export var jump_velocity: float = 6.0
@export var mouse_sensitivity: float = 0.002
@onready var camera: Camera3D = $Camera3D
var pitch: float = 0.0
var touch_move: Vector2 = Vector2.ZERO
var touch_look_id: int = -1
var last_touch: Vector2 = Vector2.ZERO
var touch_run: bool = false
var touch_jump: bool = false

func _ready() -> void:
	if not OS.has_feature("mobile"):
		Input.mouse_mode = Input.MOUSE_MODE_CAPTURED

func _unhandled_input(event: InputEvent) -> void:
	if event is InputEventMouseMotion and Input.mouse_mode == Input.MOUSE_MODE_CAPTURED:
		look(event.relative)
	elif event is InputEventKey and event.pressed and event.keycode == KEY_ESCAPE:
		Input.mouse_mode = Input.MOUSE_MODE_VISIBLE if Input.mouse_mode == Input.MOUSE_MODE_CAPTURED else Input.MOUSE_MODE_CAPTURED
	elif event is InputEventScreenTouch:
		if event.pressed and event.position.x > get_viewport().get_visible_rect().size.x * 0.5 and touch_look_id == -1:
			touch_look_id = event.index
			last_touch = event.position
		elif not event.pressed and event.index == touch_look_id:
			touch_look_id = -1
	elif event is InputEventScreenDrag and event.index == touch_look_id:
		look((event.position - last_touch) * 1.5)
		last_touch = event.position

func look(movement: Vector2) -> void:
	rotate_y(-movement.x * mouse_sensitivity)
	pitch = clampf(pitch - movement.y * mouse_sensitivity, -1.4, 1.4)
	camera.rotation.x = pitch

func _physics_process(delta: float) -> void:
	if not is_on_floor():
		velocity.y -= 18.0 * delta
	elif Input.is_key_pressed(KEY_SPACE) or touch_jump:
		velocity.y = jump_velocity
		touch_jump = false
	var input_dir := Vector2.ZERO
	if Input.is_key_pressed(KEY_W): input_dir.y -= 1.0
	if Input.is_key_pressed(KEY_S): input_dir.y += 1.0
	if Input.is_key_pressed(KEY_A): input_dir.x -= 1.0
	if Input.is_key_pressed(KEY_D): input_dir.x += 1.0
	input_dir = (input_dir + touch_move).limit_length()
	var direction := (global_transform.basis * Vector3(input_dir.x, 0.0, input_dir.y)).normalized()
	var speed := run_speed if Input.is_key_pressed(KEY_SHIFT) or touch_run else walk_speed
	velocity.x = move_toward(velocity.x, direction.x * speed, speed * 12.0 * delta)
	velocity.z = move_toward(velocity.z, direction.z * speed, speed * 12.0 * delta)
	move_and_slide()