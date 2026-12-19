extends CharacterBody3D

var walk_speed := 5.0
var pitch := 0.0
var move_touch := Vector2.ZERO
var touch_look := -1
var last_touch := Vector2.ZERO
@onready var camera: Camera3D = $Camera3D

func _ready() -> void:
 if not OS.has_feature("mobile"):
  Input.mouse_mode = Input.MOUSE_MODE_CAPTURED

func _unhandled_input(event: InputEvent) -> void:
 if event is InputEventMouseMotion and Input.mouse_mode == Input.MOUSE_MODE_CAPTURED:
  _look(event.relative)
 elif event is InputEventScreenTouch:
  if event.pressed and event.position.x > get_viewport().get_visible_rect().size.x * 0.5 and touch_look == -1:
   touch_look = event.index
   last_touch = event.position
  elif not event.pressed and event.index == touch_look:
   touch_look = -1
 elif event is InputEventScreenDrag and event.index == touch_look:
  _look(event.position - last_touch)
  last_touch = event.position
 elif event is InputEventKey and event.pressed and event.keycode == KEY_ESCAPE:
  Input.mouse_mode = Input.MOUSE_MODE_VISIBLE

func _look(delta: Vector2) -> void:
 rotate_y(-delta.x * 0.003)
 pitch = clampf(pitch - delta.y * 0.003, -1.4, 1.4)
 camera.rotation.x = pitch

func _physics_process(delta: float) -> void:
 if not is_on_floor():
  velocity.y -= 18.0 * delta
 elif Input.is_key_pressed(KEY_SPACE):
  velocity.y = 6.0
 var movement := move_touch
 if Input.is_key_pressed(KEY_W): movement.y -= 1.0
 if Input.is_key_pressed(KEY_S): movement.y += 1.0
 if Input.is_key_pressed(KEY_A): movement.x -= 1.0
 if Input.is_key_pressed(KEY_D): movement.x += 1.0
 movement = movement.limit_length()
 var direction := global_transform.basis * Vector3(movement.x, 0, movement.y)
 velocity.x = direction.x * walk_speed
 velocity.z = direction.z * walk_speed
 move_and_slide()
