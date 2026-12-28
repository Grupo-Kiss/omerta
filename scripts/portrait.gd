extends Control

var face: String = "lluvia"
var art: TextureRect
var frame: ColorRect


func _ready() -> void:
	art = TextureRect.new()
	art.set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	art.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	art.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_COVERED
	art.mouse_filter = MOUSE_FILTER_IGNORE
	add_child(art)

	frame = ColorRect.new()
	frame.set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	frame.mouse_filter = MOUSE_FILTER_IGNORE
	frame.color = Color(0, 0, 0, 0)
	add_child(frame)
	set_face(face)


func set_face(next_face: String) -> void:
	face = next_face
	if art == null:
		return
	var path := _art_path(face)
	if ResourceLoader.exists(path):
		art.texture = load(path)
	queue_redraw()


func _draw() -> void:
	draw_rect(Rect2(Vector2.ZERO, size), Color(0.78, 0.64, 0.42, 0.55), false, 2.0)


func _art_path(face_id: String) -> String:
	match face_id:
		"don":
			return "res://assets/art/portrait_don.jpg"
		"elena":
			return "res://assets/art/portrait_elena.jpg"
		"rocco":
			return "res://assets/art/portrait_rocco.jpg"
		"hale":
			return "res://assets/art/portrait_hale.jpg"
		"sal":
			return "res://assets/art/portrait_sal.jpg"
		"lucia":
			return "res://assets/art/portrait_lucia.jpg"
		"moretti":
			return "res://assets/art/portrait_moretti.jpg"
		"club":
			return "res://assets/art/loc_club.jpg"
		"calle":
			return "res://assets/art/loc_calle.jpg"
		"sobre":
			return "res://assets/art/loc_sobre.jpg"
		"sangre":
			return "res://assets/art/loc_sangre.jpg"
		"muelle":
			return "res://assets/art/loc_muelle.jpg"
		_:
			return "res://assets/art/loc_lluvia.jpg"
