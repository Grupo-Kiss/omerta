extends Control

const GOLD := Color("c6a46a")
const CREAM := Color("efe4d0")
const MUTED := Color("9a8b76")
const BLOOD := Color("8b2e2e")
const PANEL := Color("14100e")
const INK := Color("0b0908")

enum Screen { TITLE, NAME, PLAY, HELP, JOURNAL, ENDING }

var screen: int = Screen.TITLE
var typing: bool = false
var full_text: String = ""
var type_index: int = 0
var type_accum: float = 0.0
var pending_notes: PackedStringArray = []
var choice_buttons: Array[Button] = []

var font_title: Font
var font_body: Font
var font_ui: Font

var bg: ColorRect
var scene_art: TextureRect
var scene_dim: ColorRect
var rain: Control
var grain: ColorRect
var title_layer: Control
var name_layer: Control
var play_layer: Control
var help_layer: Control
var journal_layer: Control
var ending_layer: Control

var chapter_label: Label
var location_label: Label
var speaker_label: Label
var role_label: Label
var body_label: RichTextLabel
var notes_label: Label
var continue_label: Label
var stats_box: HBoxContainer
var portrait: Control
var choices_box: VBoxContainer
var name_edit: LineEdit
var ending_title: Label
var ending_body: RichTextLabel
var ending_stats: Label
var journal_text: RichTextLabel
var continue_btn: Button


func _ready() -> void:
	randomize()
	_build_fonts()
	_build_ui()
	_show_title()
	set_process(true)
	set_process_unhandled_input(true)
	if OS.get_cmdline_user_args().has("--smoke") or OS.get_cmdline_user_args().has("--smoke-door") or OS.get_cmdline_user_args().has("--smoke-open"):
		call_deferred("_run_smoke")
	if OS.get_cmdline_user_args().has("--shot"):
		call_deferred("_run_shots")


func _process(delta: float) -> void:
	if rain:
		rain.queue_redraw()
	if grain and grain.material:
		var mat := grain.material as ShaderMaterial
		mat.set_shader_parameter("time_seed", Time.get_ticks_msec() / 40.0)
	if typing:
		type_accum += delta
		while typing and type_accum >= 0.016:
			type_accum -= 0.016
			type_index = mini(type_index + 2, full_text.length())
			body_label.visible_characters = type_index
			if type_index % 6 == 0:
				Audio.play_type()
			if type_index >= full_text.length():
				_finish_typing()


func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("ui_cancel"):
		if screen == Screen.JOURNAL or screen == Screen.HELP:
			_close_overlays()
			get_viewport().set_input_as_handled()
			return
		if screen == Screen.PLAY:
			_toggle_journal()
			get_viewport().set_input_as_handled()
			return
	if event is InputEventKey and event.pressed and not event.echo:
		var key := event as InputEventKey
		if screen == Screen.PLAY:
			if key.keycode == KEY_J:
				_toggle_journal()
			elif key.keycode == KEY_SPACE or key.keycode == KEY_ENTER:
				_advance_or_skip()
			elif key.keycode >= KEY_1 and key.keycode <= KEY_6:
				_choose_index(key.keycode - KEY_1)
			elif key.keycode == KEY_M:
				_toggle_mute()
		elif screen == Screen.TITLE and (key.keycode == KEY_ENTER or key.keycode == KEY_SPACE):
			_show_name()
		elif screen == Screen.TITLE and key.keycode == KEY_M:
			_toggle_mute()
		elif screen == Screen.ENDING and (key.keycode == KEY_ENTER or key.keycode == KEY_SPACE):
			_show_title()
		elif key.keycode == KEY_M:
			_toggle_mute()


func _build_fonts() -> void:
	font_title = _game_font("res://assets/fonts/Cinzel-Regular.ttf", ["Bodoni 72", "Didot", "Times New Roman", "Georgia"])
	font_body = _game_font("res://assets/fonts/LibreBaskerville-Regular.ttf", ["Georgia", "Palatino", "Times New Roman"])
	font_ui = _game_font("res://assets/fonts/SourceSans3-Regular.ttf", ["Avenir Next", "Helvetica Neue", "Arial"])


func _game_font(path: String, fallback_names: Array) -> Font:
	if ResourceLoader.exists(path):
		var packed := load(path)
		if packed is Font:
			return packed
	var font := SystemFont.new()
	font.font_names = PackedStringArray(fallback_names)
	return font


func _build_ui() -> void:
	set_anchors_and_offsets_preset(PRESET_FULL_RECT)

	bg = ColorRect.new()
	bg.color = INK
	bg.set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	add_child(bg)

	scene_art = TextureRect.new()
	scene_art.set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	scene_art.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	scene_art.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_COVERED
	scene_art.mouse_filter = MOUSE_FILTER_IGNORE
	if ResourceLoader.exists("res://assets/art/bg_title.jpg"):
		scene_art.texture = load("res://assets/art/bg_title.jpg")
	add_child(scene_art)

	scene_dim = ColorRect.new()
	scene_dim.set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	scene_dim.mouse_filter = MOUSE_FILTER_IGNORE
	scene_dim.color = Color(0.04, 0.03, 0.02, 0.42)
	add_child(scene_dim)

	rain = Control.new()
	rain.set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	rain.mouse_filter = MOUSE_FILTER_IGNORE
	rain.draw.connect(_draw_rain)
	add_child(rain)

	_build_title()
	_build_name()
	_build_play()
	_build_help()
	_build_journal()
	_build_ending()

	grain = ColorRect.new()
	grain.set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	grain.mouse_filter = MOUSE_FILTER_IGNORE
	grain.color = Color(1, 1, 1, 1)
	grain.mouse_filter = MOUSE_FILTER_IGNORE
	var shader := load("res://shaders/noir.gdshader") as Shader
	var mat := ShaderMaterial.new()
	mat.shader = shader
	grain.material = mat
	add_child(grain)


func _draw_rain() -> void:
	var t := Time.get_ticks_msec() / 1000.0
	var w := rain.size.x
	var h := rain.size.y
	for i in 70:
		var x := fmod(float(i * 97) + t * (40.0 + float(i % 7) * 12.0), w + 40.0) - 20.0
		var y := fmod(float(i * 53) + t * (180.0 + float(i % 5) * 30.0), h + 40.0) - 20.0
		rain.draw_line(Vector2(x, y), Vector2(x - 8, y + 18), Color(0.7, 0.75, 0.8, 0.10), 1.0)


func _build_title() -> void:
	title_layer = _layer()
	var box := VBoxContainer.new()
	box.set_anchors_preset(PRESET_CENTER)
	box.offset_left = -320
	box.offset_right = 320
	box.offset_top = -210
	box.offset_bottom = 230
	box.add_theme_constant_override("separation", 14)
	title_layer.add_child(box)

	var kicker := _label("LITTLE ITALY  ·  CINCO NOCHES", font_ui, 14, GOLD)
	kicker.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	box.add_child(kicker)

	var title := _label("OMERTÀ", font_title, 84, CREAM)
	title.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	box.add_child(title)

	var sub := _label("El silencio es la única ley.", font_body, 22, MUTED)
	sub.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	box.add_child(sub)

	var spacer := Control.new()
	spacer.custom_minimum_size = Vector2(0, 18)
	box.add_child(spacer)

	box.add_child(_menu_button("Entrar al club", _show_name))
	continue_btn = _menu_button("Continuar la noche", _continue_game)
	box.add_child(continue_btn)
	box.add_child(_menu_button("Cómo se juega", _show_help))


func _build_name() -> void:
	name_layer = _layer()
	var box := VBoxContainer.new()
	box.set_anchors_preset(PRESET_CENTER)
	box.offset_left = -280
	box.offset_right = 280
	box.offset_top = -140
	box.offset_bottom = 160
	box.add_theme_constant_override("separation", 16)
	name_layer.add_child(box)

	var prompt := _label("¿Cómo te llaman en la calle?", font_title, 32, CREAM)
	prompt.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	box.add_child(prompt)

	name_edit = LineEdit.new()
	name_edit.placeholder_text = "Nico"
	name_edit.max_length = 18
	name_edit.alignment = HORIZONTAL_ALIGNMENT_CENTER
	name_edit.custom_minimum_size = Vector2(0, 44)
	name_edit.add_theme_font_override("font", font_body)
	name_edit.add_theme_font_size_override("font_size", 22)
	name_edit.add_theme_color_override("font_color", CREAM)
	name_edit.add_theme_color_override("font_placeholder_color", MUTED)
	var edit_style := StyleBoxFlat.new()
	edit_style.bg_color = Color("1c1714")
	edit_style.border_color = GOLD
	edit_style.set_border_width_all(1)
	edit_style.set_content_margin_all(10)
	name_edit.add_theme_stylebox_override("normal", edit_style)
	name_edit.add_theme_stylebox_override("focus", edit_style)
	name_edit.text_submitted.connect(func(_t): _start_new_game())
	box.add_child(name_edit)

	box.add_child(_menu_button("Cruzar la puerta", _start_new_game))
	box.add_child(_menu_button("Volver", _show_title))


func _build_play() -> void:
	play_layer = _layer()
	play_layer.mouse_filter = MOUSE_FILTER_STOP
	play_layer.gui_input.connect(_on_play_gui_input)

	var root := MarginContainer.new()
	root.set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	root.add_theme_constant_override("margin_left", 28)
	root.add_theme_constant_override("margin_right", 28)
	root.add_theme_constant_override("margin_top", 20)
	root.add_theme_constant_override("margin_bottom", 20)
	play_layer.add_child(root)

	var col := VBoxContainer.new()
	col.add_theme_constant_override("separation", 12)
	root.add_child(col)

	var top := HBoxContainer.new()
	top.add_theme_constant_override("separation", 16)
	col.add_child(top)

	var brand := _label("OMERTÀ", font_title, 26, GOLD)
	top.add_child(brand)

	chapter_label = _label("", font_ui, 14, MUTED)
	chapter_label.size_flags_horizontal = SIZE_EXPAND_FILL
	chapter_label.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	top.add_child(chapter_label)

	stats_box = HBoxContainer.new()
	stats_box.add_theme_constant_override("separation", 10)
	top.add_child(stats_box)

	var mid := HBoxContainer.new()
	mid.size_flags_vertical = SIZE_EXPAND_FILL
	mid.add_theme_constant_override("separation", 18)
	col.add_child(mid)

	var left := VBoxContainer.new()
	left.custom_minimum_size = Vector2(300, 0)
	left.add_theme_constant_override("separation", 8)
	mid.add_child(left)

	portrait = load("res://scripts/portrait.gd").new()
	portrait.custom_minimum_size = Vector2(300, 340)
	portrait.size_flags_vertical = SIZE_EXPAND_FILL
	left.add_child(portrait)

	speaker_label = _label("", font_title, 24, CREAM)
	left.add_child(speaker_label)
	role_label = _label("", font_ui, 13, GOLD)
	left.add_child(role_label)
	location_label = _label("", font_ui, 13, MUTED)
	left.add_child(location_label)

	var right := VBoxContainer.new()
	right.size_flags_horizontal = SIZE_EXPAND_FILL
	right.add_theme_constant_override("separation", 10)
	mid.add_child(right)

	var paper := PanelContainer.new()
	paper.size_flags_vertical = SIZE_EXPAND_FILL
	var paper_style := StyleBoxFlat.new()
	paper_style.bg_color = Color(0.09, 0.07, 0.06, 0.88)
	paper_style.border_color = Color(0.78, 0.64, 0.42, 0.28)
	paper_style.set_border_width_all(1)
	paper_style.set_content_margin_all(22)
	paper.add_theme_stylebox_override("panel", paper_style)
	right.add_child(paper)

	body_label = RichTextLabel.new()
	body_label.bbcode_enabled = false
	body_label.fit_content = false
	body_label.scroll_active = false
	body_label.size_flags_vertical = SIZE_EXPAND_FILL
	body_label.add_theme_font_override("normal_font", font_body)
	body_label.add_theme_font_size_override("normal_font_size", 22)
	body_label.add_theme_color_override("default_color", CREAM)
	paper.add_child(body_label)

	notes_label = _label("", font_ui, 14, GOLD)
	right.add_child(notes_label)

	continue_label = _label("Espacio para seguir", font_ui, 13, MUTED)
	right.add_child(continue_label)

	choices_box = VBoxContainer.new()
	choices_box.add_theme_constant_override("separation", 8)
	right.add_child(choices_box)

	var hint := _label("1-6 elegir    ·    J libreta    ·    M sonido    ·    Esc cierra    ·    Espacio o clic para seguir", font_ui, 12, Color(0.6, 0.54, 0.46, 0.8))
	col.add_child(hint)
	for child in play_layer.get_children():
		_ignore_mouse(child)
	choices_box.mouse_filter = MOUSE_FILTER_PASS
	play_layer.mouse_filter = MOUSE_FILTER_STOP


func _build_help() -> void:
	help_layer = _layer()
	help_layer.gui_input.connect(func(ev):
		if ev is InputEventMouseButton and ev.pressed:
			_close_overlays()
	)
	var panel := _overlay_panel(help_layer)
	var box := VBoxContainer.new()
	box.add_theme_constant_override("separation", 12)
	panel.add_child(box)
	box.add_child(_label("CÓMO SE JUEGA", font_title, 32, GOLD))
	var txt := RichTextLabel.new()
	txt.fit_content = true
	txt.scroll_active = false
	txt.custom_minimum_size = Vector2(640, 280)
	txt.add_theme_font_override("normal_font", font_body)
	txt.add_theme_font_size_override("normal_font_size", 18)
	txt.add_theme_color_override("default_color", CREAM)
	txt.text = "Omertà es una historia de cinco noches. Cada decisión mueve respeto, silencio, calor policial, calle y dinero.\n\nAlgunas puertas se abren solo si tenés lo necesario. Otras se cierran para siempre.\n\nEspacio o clic: saltar el texto o seguir.\n1 a 6: elegir.\nJ: abrir la libreta.\nM: silenciar o devolver el sonido.\n\nNo hay una sola forma de salir de Little Italy. Hay formas de salir vivo, de salir limpio, o de no salir."
	box.add_child(txt)
	box.add_child(_menu_button("Cerrar", _close_overlays))


func _build_journal() -> void:
	journal_layer = _layer()
	var panel := _overlay_panel(journal_layer)
	var box := VBoxContainer.new()
	box.add_theme_constant_override("separation", 12)
	panel.add_child(box)
	box.add_child(_label("LIBRETA", font_title, 32, GOLD))
	journal_text = RichTextLabel.new()
	journal_text.fit_content = false
	journal_text.custom_minimum_size = Vector2(680, 340)
	journal_text.size_flags_vertical = SIZE_EXPAND_FILL
	journal_text.add_theme_font_override("normal_font", font_body)
	journal_text.add_theme_font_size_override("normal_font_size", 18)
	journal_text.add_theme_color_override("default_color", CREAM)
	box.add_child(journal_text)
	box.add_child(_menu_button("Cerrar libreta", _close_overlays))
	box.add_child(_menu_button("Volver al titulo", _show_title))


func _build_ending() -> void:
	ending_layer = _layer()
	var box := VBoxContainer.new()
	box.set_anchors_preset(PRESET_CENTER)
	box.offset_left = -380
	box.offset_right = 380
	box.offset_top = -250
	box.offset_bottom = 260
	box.add_theme_constant_override("separation", 12)
	ending_layer.add_child(box)
	var kicker := _label("FINAL", font_ui, 14, GOLD)
	kicker.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	box.add_child(kicker)
	ending_title = _label("", font_title, 40, CREAM)
	ending_title.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	ending_title.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	box.add_child(ending_title)
	ending_body = RichTextLabel.new()
	ending_body.fit_content = true
	ending_body.scroll_active = false
	ending_body.custom_minimum_size = Vector2(0, 180)
	ending_body.add_theme_font_override("normal_font", font_body)
	ending_body.add_theme_font_size_override("normal_font_size", 18)
	ending_body.add_theme_color_override("default_color", CREAM)
	box.add_child(ending_body)
	ending_stats = _label("", font_ui, 14, MUTED)
	ending_stats.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	ending_stats.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	box.add_child(ending_stats)
	box.add_child(_menu_button("Otra noche, otra vida", _show_name))
	box.add_child(_menu_button("Volver al titulo", _show_title))


func _ignore_mouse(node: Node) -> void:
	if node is Button:
		return
	if node is Control:
		(node as Control).mouse_filter = MOUSE_FILTER_IGNORE
	for child in node.get_children():
		_ignore_mouse(child)


func _layer() -> Control:
	var layer := Control.new()
	layer.set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	layer.visible = false
	add_child(layer)
	return layer


func _overlay_panel(parent: Control) -> PanelContainer:
	var dim := ColorRect.new()
	dim.color = Color(0, 0, 0, 0.72)
	dim.set_anchors_and_offsets_preset(PRESET_FULL_RECT)
	parent.add_child(dim)
	var panel := PanelContainer.new()
	panel.set_anchors_preset(PRESET_CENTER)
	panel.offset_left = -380
	panel.offset_right = 380
	panel.offset_top = -250
	panel.offset_bottom = 250
	var style := StyleBoxFlat.new()
	style.bg_color = Color("161210")
	style.border_color = GOLD
	style.set_border_width_all(1)
	style.set_content_margin_all(24)
	panel.add_theme_stylebox_override("panel", style)
	parent.add_child(panel)
	return panel


func _label(text: String, font: Font, size: int, color: Color) -> Label:
	var label := Label.new()
	label.text = text
	label.add_theme_font_override("font", font)
	label.add_theme_font_size_override("font_size", size)
	label.add_theme_color_override("font_color", color)
	return label


func _menu_button(text: String, callback: Callable) -> Button:
	var button := Button.new()
	button.text = text
	button.custom_minimum_size = Vector2(0, 42)
	button.add_theme_font_override("font", font_ui)
	button.add_theme_font_size_override("font_size", 16)
	_style_button(button, false)
	button.pressed.connect(func():
		Audio.play_sfx("click")
		callback.call()
	)
	return button


func _style_button(button: Button, choice: bool) -> void:
	var normal := StyleBoxFlat.new()
	normal.bg_color = Color("1c1714") if choice else Color("181310")
	normal.border_color = Color(0.78, 0.64, 0.42, 0.45)
	normal.set_border_width_all(1)
	normal.set_content_margin_all(10)
	var hover := normal.duplicate()
	hover.bg_color = Color("2a2118")
	hover.border_color = GOLD
	var pressed := hover.duplicate()
	pressed.bg_color = Color("3a2a1c")
	button.add_theme_stylebox_override("normal", normal)
	button.add_theme_stylebox_override("hover", hover)
	button.add_theme_stylebox_override("pressed", pressed)
	button.add_theme_stylebox_override("focus", hover)
	button.add_theme_color_override("font_color", CREAM)
	button.add_theme_color_override("font_hover_color", GOLD)
	button.add_theme_color_override("font_pressed_color", CREAM)
	button.alignment = HORIZONTAL_ALIGNMENT_LEFT if choice else HORIZONTAL_ALIGNMENT_CENTER


func _show_title() -> void:
	screen = Screen.TITLE
	_hide_all()
	title_layer.visible = true
	continue_btn.visible = GameState.has_save()
	continue_btn.disabled = not GameState.has_save()
	_set_scene_art("res://assets/art/bg_title.jpg", 0.38)
	Audio.play_title()


func _show_name() -> void:
	screen = Screen.NAME
	_hide_all()
	name_layer.visible = true
	name_edit.text = ""
	name_edit.grab_focus()
	_set_scene_art("res://assets/art/bg_title.jpg", 0.5)
	Audio.play_sfx("click")


func _show_help() -> void:
	screen = Screen.HELP
	help_layer.visible = true


func _toggle_journal() -> void:
	if screen == Screen.JOURNAL:
		_close_overlays()
		return
	if screen != Screen.PLAY:
		return
	screen = Screen.JOURNAL
	var lines: PackedStringArray = []
	lines.append("Nombre: %s" % GameState.player_name)
	lines.append("Noche: %d" % GameState.night)
	lines.append("")
	if GameState.journal.is_empty():
		lines.append("Todavia no hay nada escrito. Eso tambien es una forma de omerta.")
	else:
		for entry in GameState.journal:
			lines.append("· " + entry)
	journal_text.text = "\n".join(lines)
	journal_layer.visible = true


func _close_overlays() -> void:
	help_layer.visible = false
	journal_layer.visible = false
	if GameState.started and play_layer.visible:
		screen = Screen.PLAY
	elif ending_layer.visible:
		screen = Screen.ENDING
	else:
		screen = Screen.TITLE
		title_layer.visible = true


func _hide_all() -> void:
	title_layer.visible = false
	name_layer.visible = false
	play_layer.visible = false
	help_layer.visible = false
	journal_layer.visible = false
	ending_layer.visible = false


func _start_new_game() -> void:
	GameState.reset_run(name_edit.text)
	GameState.clear_save()
	_enter_play()
	_goto(Story.start_id())


func _continue_game() -> void:
	if not GameState.load_game():
		_show_name()
		return
	_enter_play()
	_goto(GameState.beat_id)


func _enter_play() -> void:
	screen = Screen.PLAY
	_hide_all()
	play_layer.visible = true


func _goto(beat_id: String) -> void:
	var forced := GameState.forced_ending()
	if forced != "" and not str(beat_id).begins_with("end_"):
		beat_id = forced
	if not Story.has_beat(beat_id):
		beat_id = "end_ghost"
	GameState.beat_id = beat_id
	var beat: Dictionary = Story.get_beat(beat_id)
	if beat.has("night"):
		GameState.night = int(beat["night"])
	if beat.has("fx"):
		pending_notes = GameState.apply_effects(beat["fx"])
	else:
		pending_notes = PackedStringArray()
	_render_beat(beat)
	GameState.save_game()


func _render_beat(beat: Dictionary) -> void:
	chapter_label.text = str(beat.get("ch", ""))
	location_label.text = str(beat.get("loc", ""))
	var who := str(beat.get("who", ""))
	speaker_label.text = who if who != "" else GameState.player_name
	role_label.text = str(beat.get("role", ""))
	var face := str(beat.get("face", "lluvia"))
	portrait.set_face(face)
	_set_scene_art(_backdrop_for(face, str(beat.get("loc", ""))), 0.62)
	Audio.play_for_beat(face, str(beat.get("loc", "")))
	_refresh_stats()

	full_text = Story.interpolate(str(beat.get("text", "")), GameState.player_name)
	body_label.text = full_text
	body_label.visible_characters = 0
	type_index = 0
	type_accum = 0.0
	typing = true
	continue_label.visible = false
	notes_label.text = _notes_text()
	_clear_choices()

	if beat.has("ending"):
		typing = true


func _notes_text() -> String:
	var bits: PackedStringArray = []
	for note in pending_notes:
		if note != "":
			bits.append(note)
	return "   ".join(bits)


func _finish_typing() -> void:
	typing = false
	body_label.visible_characters = -1
	var beat: Dictionary = Story.get_beat(GameState.beat_id)
	if beat.has("ending"):
		_show_ending(beat)
		return
	if beat.has("resolve"):
		continue_label.visible = true
		continue_label.text = "Espacio para conocer el precio"
		return
	var choices := _available_choices(beat)
	if choices.is_empty():
		continue_label.visible = true
		continue_label.text = "Espacio para seguir"
	else:
		continue_label.visible = false
		_show_choices(choices)


func _available_choices(beat: Dictionary) -> Array:
	var result: Array = []
	if not beat.has("choices"):
		return result
	for raw in beat["choices"]:
		var choice: Dictionary = raw
		if choice.has("once") and GameState.has_flag(str(choice["once"])):
			continue
		if choice.has("need_flag") and str(choice["need_flag"]) != "" and not GameState.has_flag(str(choice["need_flag"])):
			continue
		if choice.has("hide_flag") and GameState.has_flag(str(choice["hide_flag"])):
			continue
		if choice.has("need"):
			var need: Dictionary = choice["need"]
			var ok := true
			for stat_name in need.keys():
				if GameState.get_stat(str(stat_name)) < int(need[stat_name]):
					ok = false
					break
			if not ok:
				continue
		result.append(choice)
	return result


func _show_choices(choices: Array) -> void:
	_clear_choices()
	var i := 0
	for choice in choices:
		var button := Button.new()
		var hint := str(choice.get("hint", ""))
		var label := "%d  %s" % [i + 1, str(choice.get("text", "..."))]
		if hint != "":
			label += "   [%s]" % hint
		button.text = label
		button.custom_minimum_size = Vector2(0, 40)
		button.add_theme_font_override("font", font_ui)
		button.add_theme_font_size_override("font_size", 16)
		_style_button(button, true)
		button.mouse_filter = MOUSE_FILTER_STOP
		var captured: Dictionary = choice
		button.pressed.connect(func():
			Audio.play_sfx("choice")
			_pick_choice(captured)
		)
		choices_box.add_child(button)
		choice_buttons.append(button)
		i += 1


func _clear_choices() -> void:
	for child in choices_box.get_children():
		child.queue_free()
	choice_buttons.clear()


func _choose_index(index: int) -> void:
	if typing:
		_skip_typing()
		return
	if index < 0 or index >= choice_buttons.size():
		return
	choice_buttons[index].emit_signal("pressed")


func _pick_choice(choice: Dictionary) -> void:
	if choice.has("once"):
		GameState.set_flag(str(choice["once"]))
	if choice.has("fx"):
		pending_notes = GameState.apply_effects(choice["fx"])
	GameState.path_log.append(str(choice.get("text", "")))
	if choice.has("check"):
		var check: Dictionary = choice["check"]
		var passed := GameState.check_passes(check)
		_goto(str(check.get("ok" if passed else "fail", "end_ghost")))
		return
	_goto(str(choice.get("next", "end_ghost")))


func _advance_or_skip() -> void:
	if screen != Screen.PLAY:
		return
	if typing:
		_skip_typing()
		return
	if choice_buttons.size() > 0:
		return
	var beat: Dictionary = Story.get_beat(GameState.beat_id)
	if beat.has("resolve"):
		_goto(GameState.resolve_ending(str(beat["resolve"])))
		return
	if beat.has("next"):
		_goto(str(beat["next"]))


func _skip_typing() -> void:
	type_index = full_text.length()
	body_label.visible_characters = -1
	_finish_typing()


func _on_play_gui_input(event: InputEvent) -> void:
	if event is InputEventMouseButton and event.pressed and event.button_index == MOUSE_BUTTON_LEFT:
		if screen == Screen.PLAY:
			_advance_or_skip()


func _refresh_stats() -> void:
	for child in stats_box.get_children():
		child.queue_free()
	_add_stat("RESPETO", GameState.respeto, false)
	_add_stat("OMERTÀ", GameState.omerta, false)
	_add_stat("CALOR", GameState.calor, true)
	_add_stat("CALLE", GameState.calle, false)
	_add_stat("CAJA", GameState.caja, false, true)


func _add_stat(label: String, value: int, danger: bool, money: bool = false) -> void:
	var box := VBoxContainer.new()
	box.add_theme_constant_override("separation", 0)
	var name_l := _label(label, font_ui, 10, MUTED)
	name_l.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	box.add_child(name_l)
	var shown := "$%d" % value if money else str(value)
	var color := BLOOD if danger and value >= 7 else GOLD
	var value_l := _label(shown, font_ui, 16, color)
	value_l.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	box.add_child(value_l)
	stats_box.add_child(box)


func _toggle_mute() -> void:
	Audio.toggle_mute()


func _set_scene_art(path: String, dim: float) -> void:
	if scene_art == null:
		return
	if ResourceLoader.exists(path):
		scene_art.texture = load(path)
	if scene_dim:
		scene_dim.color = Color(0.04, 0.03, 0.02, dim)


func _backdrop_for(face: String, location: String) -> String:
	var loc := location.to_lower()
	if "muelle" in loc:
		return "res://assets/art/loc_muelle.jpg"
	if face == "sobre":
		return "res://assets/art/loc_sobre.jpg"
	if face == "sangre":
		return "res://assets/art/loc_sangre.jpg"
	if face in ["club", "don", "elena"] or "club" in loc:
		return "res://assets/art/loc_club.jpg"
	if face in ["sal", "lucia"] or "panader" in loc:
		return "res://assets/art/loc_calle.jpg"
	if face in ["calle"] or "calle" in loc:
		return "res://assets/art/loc_calle.jpg"
	return "res://assets/art/loc_lluvia.jpg"


func _save_shot(shot_name: String) -> void:
	await RenderingServer.frame_post_draw
	await get_tree().process_frame
	await RenderingServer.frame_post_draw
	var img := get_viewport().get_texture().get_image()
	var dir := "res://.godot/shots"
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(dir))
	img.save_png("%s/%s.png" % [dir, shot_name])
	print("SHOT ", shot_name)


func _run_shots() -> void:
	await get_tree().process_frame
	await _save_shot("01_title")
	_show_help()
	await _save_shot("02_help")
	_close_overlays()
	_show_name()
	name_edit.text = "Nico"
	await _save_shot("03_name")
	_start_new_game()
	_skip_typing()
	await _save_shot("04_intro")
	# Advance to the first real choice.
	var guard := 0
	while choice_buttons.is_empty() and guard < 12:
		guard += 1
		_advance_or_skip()
		_skip_typing()
	await _save_shot("05_choice")
	if choice_buttons.size() > 0:
		choice_buttons[0].emit_signal("pressed")
		_skip_typing()
	await _save_shot("06_club")
	_toggle_journal()
	await _save_shot("07_journal")
	print("SHOTS DONE")
	get_tree().quit(0)


func _run_smoke() -> void:
	name_edit.text = "Nico"
	_start_new_game()
	var guard := 0
	while screen != Screen.ENDING and guard < 240:
		guard += 1
		if typing:
			_skip_typing()
		if screen == Screen.ENDING:
			break
		if choice_buttons.size() > 0:
			var pick := 0
			if OS.get_cmdline_user_args().has("--smoke-door"):
				pick = mini(choice_buttons.size() - 1, 2)
			elif OS.get_cmdline_user_args().has("--smoke-open") and choice_buttons.size() > 1:
				pick = 1
			choice_buttons[pick].emit_signal("pressed")
		else:
			_advance_or_skip()
		await get_tree().process_frame
	if screen != Screen.ENDING:
		push_error("SMOKE FAIL: no ending after %d steps, beat=%s" % [guard, GameState.beat_id])
		get_tree().quit(1)
		return
	print("SMOKE OK ending=", ending_title.text, " beat=", GameState.beat_id, " steps=", guard)
	get_tree().quit(0)


func _show_ending(beat: Dictionary) -> void:
	screen = Screen.ENDING
	play_layer.visible = false
	ending_layer.visible = true
	ending_title.text = str(beat.get("ending", "Final"))
	ending_body.text = Story.interpolate(str(beat.get("text", "")), GameState.player_name)
	ending_stats.text = "Respeto %d   Omertà %d   Calor %d   Calle %d   Caja $%d\n%s" % [
		GameState.respeto, GameState.omerta, GameState.calor, GameState.calle, GameState.caja, GameState.player_name
	]
	GameState.clear_save()
	GameState.started = false
	Audio.play_sfx("sting")
	_set_scene_art("res://assets/art/bg_title.jpg", 0.55)
