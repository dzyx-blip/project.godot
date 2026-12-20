class_name Background
extends CanvasLayer
## Latar berlapis (parallax) yang digambar lewat kode agar game langsung jalan.
## Nanti bisa diganti gambar tangan (PNG) per lapisan; palet juga dipakai platform.

const VIEW_W := 1920.0

const PALETTES := {
	"meadow": {"sky_top": "ffe3ef", "sky_bottom": "c8e8f7", "far": "dccbfa", "near": "cbe8d2",
		"decor": "trees", "decor_color": "ffb7d0", "decor_trunk": "b98a8f",
		"ground_top": "cbe8d2", "ground_body": "ecc9c4", "float": "dccbfa", "outline": "7a5560",
		"clouds": true, "stars": false},
	"forest": {"sky_top": "e9dcff", "sky_bottom": "c9ead9", "far": "b9a6e6", "near": "9ed2b4",
		"decor": "mushrooms", "decor_color": "d6b8ff", "decor_trunk": "f3e6ff",
		"ground_top": "a9dcb9", "ground_body": "cdb4d8", "float": "e4d6ff", "outline": "5f4a73",
		"clouds": true, "stars": false},
	"seaside": {"sky_top": "d9f0ff", "sky_bottom": "fff0f5", "far": "c8e8f7", "near": "ffe6b8",
		"decor": "sea", "decor_color": "8fd0ee", "decor_trunk": "ffffff",
		"ground_top": "fff0b8", "ground_body": "f2d3b8", "float": "ffd6e7", "outline": "7a5a55",
		"clouds": true, "stars": false},
	"clouds": {"sky_top": "c8e8f7", "sky_bottom": "fff0f5", "far": "ffffff", "near": "ffe3ef",
		"decor": "clouds", "decor_color": "ffffff", "decor_trunk": "ffffff",
		"ground_top": "ffffff", "ground_body": "e6dcff", "float": "c8e8f7", "outline": "6d6a96",
		"clouds": true, "stars": false},
	"night": {"sky_top": "3a3470", "sky_bottom": "8a6fb8", "far": "5b4a96", "near": "49407f",
		"decor": "glowflowers", "decor_color": "ffe9a8", "decor_trunk": "7d6cc0",
		"ground_top": "6d5fb0", "ground_body": "4a3f7a", "float": "8e7cc3", "outline": "e9dcff",
		"clouds": false, "stars": true},
	"castle": {"sky_top": "ffd6e7", "sky_bottom": "dccbfa", "far": "e6c4ea", "near": "d6b5e8",
		"decor": "castle", "decor_color": "f3d6f0", "decor_trunk": "c9a2dc",
		"ground_top": "ffd6e7", "ground_body": "e8c0dc", "float": "fff0f5", "outline": "7a4d78",
		"clouds": true, "stars": false},
}

var pal: Dictionary = {}
var camera: Camera2D = null
var drift := false
var _layers: Array = []
var _time := 0.0


static func palette(kind: String) -> Dictionary:
	return PALETTES.get(kind, PALETTES["meadow"])


func setup(kind: String, level_width: float, cam: Camera2D = null, drift_mode: bool = false) -> void:
	layer = -10
	pal = palette(kind)
	camera = cam
	drift = drift_mode
	var specs := [["sky", 0.0], ["stars", 0.02], ["clouds", 0.1], ["far", 0.2], ["near", 0.4], ["decor", 0.65]]
	for s in specs:
		var layer_kind: String = s[0]
		var factor: float = s[1]
		if layer_kind == "stars" and not bool(pal.get("stars", false)):
			continue
		if layer_kind == "clouds" and not bool(pal.get("clouds", true)):
			continue
		var node := BgLayer.new()
		node.layer_kind = layer_kind
		node.pal = pal
		var span := 3200.0 if drift_mode else maxf(level_width, VIEW_W)
		node.width = VIEW_W + (span - VIEW_W) * factor + 100.0
		add_child(node)
		_layers.append({"node": node, "factor": factor})


func _process(delta: float) -> void:
	_time += delta
	var cam_left := 0.0
	if drift:
		cam_left = (0.5 - 0.5 * cos(_time * 0.07)) * 1300.0
	elif camera != null and is_instance_valid(camera):
		var vis_w := get_viewport().get_visible_rect().size.x
		cam_left = maxf(0.0, camera.get_screen_center_position().x - vis_w / 2.0)
	for entry in _layers:
		var node: Node2D = entry["node"]
		node.position.x = -cam_left * float(entry["factor"])


class BgLayer extends Node2D:
	var layer_kind := ""
	var pal: Dictionary = {}
	var width := 3000.0

	func _c(key: String, fallback: String = "ffffff") -> Color:
		return Color(str(pal.get(key, fallback)))

	func _draw() -> void:
		var rng := RandomNumberGenerator.new()
		rng.seed = hash(layer_kind) + 7
		match layer_kind:
			"sky":
				_sky()
			"stars":
				for i in 110:
					var p := Vector2(rng.randf() * width, rng.randf() * 430.0)
					draw_circle(p, rng.randf_range(1.2, 2.8), Color(1, 1, 0.9, rng.randf_range(0.5, 1.0)))
			"clouds":
				for i in int(width / 380.0):
					_cloud(Vector2(rng.randf() * width, rng.randf_range(60.0, 250.0)), rng.randf_range(0.7, 1.3), Color(1, 1, 1, 0.8))
			"far":
				_hills(rng, _c("far"), 470.0, 70.0)
			"near":
				_hills(rng, _c("near"), 540.0, 50.0)
			"decor":
				_decor(rng)

	func _sky() -> void:
		var top := _c("sky_top")
		var bottom := _c("sky_bottom")
		draw_polygon(PackedVector2Array([Vector2(-700, -200), Vector2(2900, -200), Vector2(2900, 900), Vector2(-700, 900)]),
			PackedColorArray([top, top, bottom, bottom]))

	func _cloud(p: Vector2, s: float, col: Color) -> void:
		draw_circle(p, 34.0 * s, col)
		draw_circle(p + Vector2(38, 8) * s, 28.0 * s, col)
		draw_circle(p + Vector2(-38, 10) * s, 24.0 * s, col)
		draw_circle(p + Vector2(70, 16) * s, 20.0 * s, col)
		draw_rect(Rect2(p + Vector2(-60, 10) * s, Vector2(140, 26) * s), col)

	func _hills(rng: RandomNumberGenerator, color: Color, base: float, amp: float) -> void:
		var pts := PackedVector2Array()
		var p1 := rng.randf() * TAU
		var p2 := rng.randf() * TAU
		var x := -20.0
		while x <= width + 20.0:
			var y := base + sin(x * 0.0035 + p1) * amp + sin(x * 0.011 + p2) * amp * 0.35
			pts.append(Vector2(x, y))
			x += 40.0
		pts.append(Vector2(width + 20.0, 840.0))
		pts.append(Vector2(-20.0, 840.0))
		draw_colored_polygon(pts, color)

	func _decor(rng: RandomNumberGenerator) -> void:
		var col := _c("decor_color")
		var trunk := _c("decor_trunk")
		var kind := str(pal.get("decor", "trees"))
		var x := 80.0
		match kind:
			"trees":
				while x < width:
					var h := rng.randf_range(70.0, 120.0)
					draw_rect(Rect2(x - 8, 610 - h, 16, h), trunk)
					draw_circle(Vector2(x, 610 - h), rng.randf_range(44.0, 62.0), col)
					draw_circle(Vector2(x - 30, 610 - h + 18), 34.0, col)
					draw_circle(Vector2(x + 30, 610 - h + 18), 34.0, col)
					x += rng.randf_range(260.0, 420.0)
			"mushrooms":
				while x < width:
					var h := rng.randf_range(60.0, 130.0)
					var r := rng.randf_range(50.0, 80.0)
					draw_rect(Rect2(x - 12, 610 - h, 24, h), trunk)
					var cap := PackedVector2Array()
					for i in 17:
						var a := PI + PI * i / 16.0
						cap.append(Vector2(x + cos(a) * r, 610 - h + sin(a) * r * 0.8))
					draw_colored_polygon(cap, col)
					draw_circle(Vector2(x - r * 0.3, 610 - h - r * 0.3), 7.0, Color(1, 1, 1, 0.7))
					draw_circle(Vector2(x + r * 0.35, 610 - h - r * 0.15), 5.0, Color(1, 1, 1, 0.7))
					x += rng.randf_range(220.0, 380.0)
			"sea":
				var pts := PackedVector2Array()
				var xx := -20.0
				while xx <= width + 20.0:
					pts.append(Vector2(xx, 470.0 + sin(xx * 0.02) * 6.0))
					xx += 30.0
				pts.append(Vector2(width + 20.0, 840.0))
				pts.append(Vector2(-20.0, 840.0))
				draw_colored_polygon(pts, col)
				for i in int(width / 200.0):
					var wx := rng.randf() * width
					draw_line(Vector2(wx, 500.0 + rng.randf() * 90.0), Vector2(wx + 60.0, 500.0 + rng.randf() * 90.0), Color(1, 1, 1, 0.5), 3.0)
			"clouds":
				while x < width:
					_cloud(Vector2(x, 600.0 + rng.randf_range(-20.0, 40.0)), rng.randf_range(1.4, 2.2), Color(1, 1, 1, 0.9))
					x += rng.randf_range(260.0, 420.0)
			"glowflowers":
				while x < width:
					var p := Vector2(x, 600.0 - rng.randf_range(0.0, 40.0))
					draw_line(p, p + Vector2(0, 40), trunk, 4.0)
					draw_circle(p, 26.0, Color(col, 0.18))
					draw_circle(p, 16.0, Color(col, 0.4))
					draw_circle(p, 8.0, col)
					x += rng.randf_range(90.0, 200.0)
			"castle":
				while x < width:
					var h := rng.randf_range(160.0, 300.0)
					draw_rect(Rect2(x - 30, 600 - h, 60, h), col)
					draw_colored_polygon(PackedVector2Array([Vector2(x - 42, 600 - h), Vector2(x, 600 - h - 70), Vector2(x + 42, 600 - h)]), trunk)
					draw_rect(Rect2(x - 8, 600 - h * 0.6, 16, 28), trunk)
					x += rng.randf_range(240.0, 420.0)
