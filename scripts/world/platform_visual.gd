class_name PlatformVisual
extends Node2D
## Gambar platform bergaya kartun: sudut membulat, garis tepi hangat, bunga kecil di rumput.

var size := Vector2(100, 24)
var kind := "ground"
var pal: Dictionary = {}


func _draw() -> void:
	var outline := Color(str(pal.get("outline", "7a5560")))
	if kind == "ground":
		var body := StyleBoxFlat.new()
		body.bg_color = Color(str(pal.get("ground_body", "ecc9c4")))
		body.border_color = outline
		body.set_border_width_all(4)
		body.corner_radius_top_left = 22
		body.corner_radius_top_right = 22
		draw_style_box(body, Rect2(Vector2.ZERO, size))
		var grass := StyleBoxFlat.new()
		grass.bg_color = Color(str(pal.get("ground_top", "cbe8d2")))
		grass.border_color = outline
		grass.set_border_width_all(4)
		grass.corner_radius_top_left = 22
		grass.corner_radius_top_right = 22
		grass.corner_radius_bottom_left = 10
		grass.corner_radius_bottom_right = 10
		draw_style_box(grass, Rect2(Vector2.ZERO, Vector2(size.x, 34)))
		var rng := RandomNumberGenerator.new()
		rng.seed = int(get_parent().position.x) + 13
		var x := 50.0
		while x < size.x - 40.0:
			if rng.randf() < 0.55:
				var c := Vector2(x, rng.randf_range(12.0, 24.0))
				draw_circle(c, 5.0, Color("ffb7d0"))
				draw_circle(c, 2.0, Color("fff0b8"))
			x += 64.0
	else:
		var sb := StyleBoxFlat.new()
		sb.bg_color = Color(str(pal.get("float", "dccbfa")))
		sb.border_color = outline
		sb.set_border_width_all(3)
		sb.set_corner_radius_all(12)
		draw_style_box(sb, Rect2(Vector2.ZERO, size))
		draw_line(Vector2(14, 6), Vector2(size.x - 14, 6), Color(1, 1, 1, 0.55), 3.0)
		if kind == "moving":
			draw_colored_polygon(Art.heart_points(Vector2(size.x / 2.0, size.y / 2.0 + 2), 0.45), Color(1, 1, 1, 0.8))
