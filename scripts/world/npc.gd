class_name NPC
extends Interactable
## NPC / papan / objek bicara. Dialog dipilih lewat "rules" di data level.

const TEXTURES := {
	"rabbit": ["mochi", 0.45], "sign": ["sign", 0.6], "fairy": ["fairy", 0.5],
	"bird": ["bird", 0.4], "villager": ["villager", 0.5], "keeper": ["villager", 0.5],
	"you": ["you", 0.5], "cat": ["miu", 0.45], "bear": ["bubu", 0.45],
}

var npc_id := ""
var display_name := ""
var rules: Array = []
var sprite: Sprite2D
var _busy := false


func setup(data: Dictionary) -> void:
	npc_id = str(data.get("id", ""))
	display_name = str(data.get("name", ""))
	rules = data.get("rules", [])
	position = Vector2(float(data.get("x", 0)), float(data.get("y", 0)))
	var spec: Array = TEXTURES.get(str(data.get("type", "sign")), ["villager", 0.5])
	sprite = Art.bottom_sprite(Art.character(str(spec[0])), float(spec[1]))
	add_child(sprite)
	add_shape(Vector2(130, 130), Vector2(0, -65))
	prompt_height = 150.0 if str(data.get("type", "")) != "sign" else 125.0
	if str(data.get("type", "sign")) != "sign":
		var tw := create_tween().set_loops()
		tw.tween_property(sprite, "scale:y", float(spec[1]) * 1.03, 0.9).set_trans(Tween.TRANS_SINE)
		tw.tween_property(sprite, "scale:y", float(spec[1]), 0.9).set_trans(Tween.TRANS_SINE)


func interact(player: Node) -> void:
	if _busy:
		return
	var rule := Rules.pick(rules)
	if rule.is_empty():
		return
	_busy = true
	if player is Node2D:
		sprite.flip_h = (player as Node2D).global_position.x < global_position.x
	await DialogueManager.play(str(rule.get("dialogue", "")))
	for f in rule.get("set_flags", []):
		GameState.set_flag(str(f))
	QuestManager.report("talk", npc_id)
	SaveManager.save_game()
	_busy = false
