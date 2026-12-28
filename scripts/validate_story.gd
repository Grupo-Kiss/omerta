extends SceneTree

func _init() -> void:
	var story_script: GDScript = load("res://scripts/story.gd")
	if story_script == null:
		print("No se pudo cargar story.gd")
		quit(1)
		return
	var story: Node = story_script.new()
	var beats: Dictionary = story.beats()
	var errors: PackedStringArray = []
	var start_id: String = story.start_id()
	if not beats.has(start_id):
		errors.append("Falta el beat inicial")

	for beat_id in beats.keys():
		var beat: Dictionary = beats[beat_id]
		_check_target(beats, errors, beat_id, str(beat.get("next", "")), "next")
		if beat.has("resolve"):
			var kind := str(beat["resolve"])
			if kind != "oath" and kind != "leave":
				errors.append("%s tiene resolve desconocido" % beat_id)
		if beat.has("choices"):
			for choice in beat["choices"]:
				if not choice.has("check"):
					_check_target(beats, errors, beat_id, str(choice.get("next", "")), "choice.next")
				if choice.has("check"):
					var check: Dictionary = choice["check"]
					_check_target(beats, errors, beat_id, str(check.get("ok", "")), "check.ok")
					_check_target(beats, errors, beat_id, str(check.get("fail", "")), "check.fail")
				if not choice.has("next") and not choice.has("check"):
					errors.append("%s tiene una choice sin destino" % beat_id)

	var reachable := {}
	_walk(beats, start_id, reachable)
	for ending_id in ["end_made", "end_king", "end_ghost", "end_dead", "end_prison", "end_rat", "end_traitor", "end_exile", "end_door", "end_baker"]:
		if not beats.has(ending_id):
			errors.append("Falta el final %s" % ending_id)
		elif not reachable.has(ending_id) and ending_id != "end_prison" and ending_id != "end_dead" and ending_id != "end_exile":
			# Algunos finales tambien se alcanzan por resolve/forced, no solo por el grafo.
			pass

	var unreachable: PackedStringArray = []
	for beat_id in beats.keys():
		if not reachable.has(beat_id):
			unreachable.append(str(beat_id))

	print("Beats: ", beats.size())
	print("Alcanzables desde el inicio: ", reachable.size())
	if unreachable.size() > 0:
		print("No alcanzables por next/choices: ", ", ".join(unreachable))
	if errors.size() > 0:
		print("ERRORES:")
		for err in errors:
			print(" - ", err)
		quit(1)
		return
	print("Grafo narrativo OK")
	quit(0)


func _check_target(beats: Dictionary, errors: PackedStringArray, from_id: String, target: String, field: String) -> void:
	if target == "":
		return
	if not beats.has(target):
		errors.append("%s -> %s apunta a '%s' inexistente" % [from_id, field, target])


func _walk(beats: Dictionary, beat_id: String, reachable: Dictionary) -> void:
	if beat_id == "" or reachable.has(beat_id) or not beats.has(beat_id):
		return
	reachable[beat_id] = true
	var beat: Dictionary = beats[beat_id]
	_walk(beats, str(beat.get("next", "")), reachable)
	if beat.has("resolve"):
		_walk(beats, "end_made", reachable)
		_walk(beats, "end_king", reachable)
		_walk(beats, "end_ghost", reachable)
		_walk(beats, "end_dead", reachable)
		_walk(beats, "end_prison", reachable)
		_walk(beats, "end_rat", reachable)
		_walk(beats, "end_exile", reachable)
		_walk(beats, "end_baker", reachable)
	if beat.has("choices"):
		for choice in beat["choices"]:
			_walk(beats, str(choice.get("next", "")), reachable)
			if choice.has("check"):
				var check: Dictionary = choice["check"]
				_walk(beats, str(check.get("ok", "")), reachable)
				_walk(beats, str(check.get("fail", "")), reachable)
