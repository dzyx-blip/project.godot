class_name ExitDoor
extends Interactable
## Lengkung mawar menuju level berikutnya. Bisa meminta flag dan jumlah item.

signal activated(next_level: String)

var next_level := ""
var requires_flags: Array = []
var requires_items: Dictionary = {}
var locked_dialogue := ""


func setup(data: Dictionary) -> void:
	next_level = str(data.get("next", "ending"))
	requires_flags = data.get("requires_flags", [])
	requires_items = data.get("requires_items", {})
	locked_dialogue = str(data.get("locked_dialogue", ""))
	position = Vector2(float(data.get("x", 0)), float(data.get("y", 0)))
	var sprite := Art.bottom_sprite(Art.obj("exit_arch"), 0.8)
	add_child(sprite)
	add_shape(Vector2(150, 190), Vector2(0, -95))
	prompt_height = 215.0


func _missing_items() -> String:
	for k in requires_items:
		var have := GameState.get_count(str(k))
		var need := int(requires_items[k])
		if have < need:
			return "Butuh %d %s (punya %d)" % [need, str(GameState.item_def(str(k)).get("name", k)), have]
	return ""


func interact(_player: Node) -> void:
	for f in requires_flags:
		if not GameState.has_flag(str(f)):
			AudioManager.play_sfx("wrong")
			if locked_dialogue != "":
				await DialogueManager.play(locked_dialogue)
			return
	var missing := _missing_items()
	if missing != "":
		AudioManager.play_sfx("wrong")
		get_tree().call_group("hud", "toast", missing)
		return
	enabled = false
	activated.emit(next_level)
