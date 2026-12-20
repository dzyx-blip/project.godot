class_name Art
extends RefCounted
## Helper pemuat tekstur. Jika file belum ada, dipakai tekstur placeholder agar game tetap jalan.


static func _load(path: String, fallback_size: Vector2) -> Texture2D:
	if ResourceLoader.exists(path):
		return load(path)
	var ph := PlaceholderTexture2D.new()
	ph.size = fallback_size
	return ph


static func obj(name: String) -> Texture2D:
	return _load("res://assets/art/objects/%s.png" % name, Vector2(64, 64))


static func character(name: String) -> Texture2D:
	return _load("res://assets/art/characters/%s.png" % name, Vector2(192, 256))


static func background(name: String) -> Texture2D:
	return _load("res://assets/art/backgrounds/%s.png" % name, Vector2(1280, 720))


## Sprite dengan titik asal di tengah-bawah (kaki), cocok untuk objek yang berdiri di tanah.
static func bottom_sprite(tex: Texture2D, scale_factor: float = 1.0) -> Sprite2D:
	var s := Sprite2D.new()
	s.texture = tex
	s.offset = Vector2(0, -tex.get_height() / 2.0)
	s.scale = Vector2(scale_factor, scale_factor)
	return s


## Titik poligon bentuk hati, berpusat di `center`. scale 1.0 kira-kira selebar 32 px.
static func heart_points(center: Vector2, scale_factor: float = 1.0) -> PackedVector2Array:
	var pts := PackedVector2Array()
	for i in 40:
		var t := TAU * i / 40.0
		var x := 16.0 * pow(sin(t), 3.0)
		var y := -(13.0 * cos(t) - 5.0 * cos(2.0 * t) - 2.0 * cos(3.0 * t) - cos(4.0 * t))
		pts.append(center + Vector2(x, y) * scale_factor)
	return pts
