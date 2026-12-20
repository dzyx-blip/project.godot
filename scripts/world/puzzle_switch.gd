class_name PuzzleSwitch
extends Interactable
## Bunga ajaib untuk puzzle urutan warna.

var color_name := "pink"
var controller: PuzzleController
var _sprite: Sprite2D
var lit := false


func setup(data: Dictionary) -> void:
	color_name = str(data.get("color", "pink"))
	position = Vector2(float(data.get("x", 0)), float(data.get("y", 0)))
	_sprite = Art.bottom_sprite(Art.obj("switch_" + color_name), 0.6)
	add_child(_sprite)
	add_shape(Vector2(100, 100), Vector2(0, -50))
	prompt_height = 115.0
	set_lit(false)


func set_lit(on: bool) -> void:
	lit = on
	_sprite.modulate = Color.WHITE if on else Color(0.66, 0.64, 0.72, 1.0)
	if on:
		var tw := create_tween()
		tw.tween_property(_sprite, "scale", Vector2(0.72, 0.72), 0.1)
		tw.tween_property(_sprite, "scale", Vector2(0.6, 0.6), 0.15)


func interact(_player: Node) -> void:
	if controller != null:
		controller.press(self)
