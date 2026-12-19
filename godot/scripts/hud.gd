extends CanvasLayer

var world: Node3D
var player: CharacterBody3D
var info: Label
var joystick_origin := Vector2.ZERO
var joystick_id := -1
var message := ""
var message_until := 0

func _ready() -> void:
	world = get_parent().get_node("City")
	player = get_parent().get_node("Player")
	var panel := PanelContainer.new()
	panel.set_anchors_preset(Control.PRESET_TOP_LEFT)
	panel.position = Vector2(12,12)
	panel.custom_minimum_size = Vector2(340,0)
	add_child(panel)
	var stack := VBoxContainer.new()
	panel.add_child(stack)
	info = Label.new()
	info.text = "Две столицы 3D | Москва\nWASD — движение, мышь — обзор"
	stack.add_child(info)
	var bank_title := Label.new()
	bank_title.text = "СБЕР • игровые операции"
	stack.add_child(bank_title)
	for entry in [["Внести 1000 ₽","deposit"],["Снять 1000 ₽","withdraw"],["Выпустить карту","card"],["Оплатить ЖКХ","utilities"]]:
		var button := Button.new()
		button.text = entry[0]
		button.pressed.connect(_bank_pressed.bind(entry[1]))
		stack.add_child(button)
	var controls := HBoxContainer.new()
	controls.set_anchors_preset(Control.PRESET_BOTTOM_LEFT)
	controls.position = Vector2(24,570)
	add_child(controls)
	for entry in [["◀",Vector2(-1,0)],["▲",Vector2(0,-1)],["▼",Vector2(0,1)],["▶",Vector2(1,0)]]:
		var button := Button.new()
		button.text = entry[0]
		button.custom_minimum_size = Vector2(68,70)
		button.button_down.connect(_move_pressed.bind(entry[1]))
		button.button_up.connect(_move_released)
		controls.add_child(button)
	var jump_button := Button.new()
	jump_button.text = "Бег"
	jump_button.position = Vector2(1080,580)
	jump_button.custom_minimum_size = Vector2(95,65)
	jump_button.button_down.connect(func(): player.touch_run = true)
	jump_button.button_up.connect(func(): player.touch_run = false)
	add_child(jump_button)
	var jump := Button.new()
	jump.text = "Прыжок"
	jump.position = Vector2(1080, 490)
	jump.custom_minimum_size = Vector2(95, 65)
	jump.pressed.connect(func(): player.touch_jump = true)
	add_child(jump)

func _move_pressed(direction: Vector2) -> void:
	player.touch_move = direction

func _move_released() -> void:
	player.touch_move = Vector2.ZERO

func _bank_pressed(action: String) -> void:
	if player.global_position.distance_to(Vector3(25,0,-18)) > 38.0:
		message = "Подойди к отделению СБЕР"
		message_until = Time.get_ticks_msec() + 2500
		return
	var result: String = world.bank_action(action)
	message = result
	message_until = Time.get_ticks_msec() + 2500

func _process(_delta: float) -> void:
	if Engine.get_process_frames() % 20 == 0:
		var status := "Две столицы 3D | Москва\nНаличные: %d ₽ • Счёт: %d ₽\nFPS: %d" % [world.cash,world.bank_balance,Engine.get_frames_per_second()]
		info.text = status + ("\n" + message if Time.get_ticks_msec() < message_until else "")