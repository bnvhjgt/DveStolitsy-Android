extends Node3D
@export var day_length_seconds: float = 600.0
@onready var sun: DirectionalLight3D = get_parent().get_node("Sun")
@onready var environment_node: WorldEnvironment = get_parent().get_node("WorldEnvironment")
var time_of_day: float = 0.5
var _elapsed: float = 0.0
func _ready() -> void:
 _update_lighting()
func _process(delta: float) -> void:
 time_of_day = fposmod(time_of_day + delta / maxf(30.0,day_length_seconds),1.0)
 _elapsed += delta
 if _elapsed >= 0.2:
  _elapsed = 0.0
  _update_lighting()
func _update_lighting() -> void:
 var angle: float = (time_of_day - 0.25) * TAU
 var elevation: float = sin(angle)
 sun.rotation = Vector3(-elevation * 1.2, -0.6, 0.0)
 sun.light_energy = maxf(0.0,elevation)*1.5
 var sky: Sky = environment_node.environment.sky
 if sky != null and sky.sky_material is ShaderMaterial:
  (sky.sky_material as ShaderMaterial).set_shader_parameter("time_of_day",time_of_day)
 var city: Node = get_parent().get_node("City")
 if city.has_method("set_window_lighting"):
  var hour: float = time_of_day*24.0
  city.set_window_lighting(0.55 if hour >= 18.0 or hour < 6.0 else 0.0)