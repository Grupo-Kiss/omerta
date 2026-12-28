extends Node

const SAVE_PATH := "user://omerta_save.json"
const STAT_MIN := 0
const STAT_MAX := 10

var player_name: String = "Nico"
var night: int = 0
var beat_id: String = "p1"
var respeto: int = 3
var omerta: int = 5
var calor: int = 1
var calle: int = 2
var caja: int = 40
var flags: Dictionary = {}
var rel: Dictionary = {
	"don": 0,
	"elena": 0,
	"rocco": 0,
	"sal": 0,
	"hale": 0,
	"moretti": 0,
}
var journal: Array[String] = []
var path_log: Array[String] = []
var started: bool = false


func reset_run(new_name: String) -> void:
	player_name = new_name.strip_edges()
	if player_name == "":
		player_name = "Nico"
	night = 0
	beat_id = "p1"
	respeto = 3
	omerta = 5
	calor = 1
	calle = 2
	caja = 40
	flags = {}
	rel = {
		"don": 0,
		"elena": 0,
		"rocco": 0,
		"sal": 0,
		"hale": 0,
		"moretti": 0,
	}
	journal = []
	path_log = []
	started = true
	add_journal("Debés ochocientos dólares. La lluvia no perdona intereses.")


func has_flag(flag_name: String) -> bool:
	return bool(flags.get(flag_name, false))


func set_flag(flag_name: String, value: bool = true) -> void:
	if flag_name == "":
		return
	flags[flag_name] = value


func add_journal(line: String) -> void:
	if line.strip_edges() == "":
		return
	if journal.has(line):
		return
	journal.append(line)


func apply_effects(fx: Dictionary) -> PackedStringArray:
	var notes: PackedStringArray = []
	if fx.is_empty():
		return notes
	if fx.has("respeto"):
		respeto = _clamp_stat(respeto + int(fx["respeto"]))
		notes.append(_delta_note("Respeto", int(fx["respeto"])))
	if fx.has("omerta"):
		omerta = _clamp_stat(omerta + int(fx["omerta"]))
		notes.append(_delta_note("Omertà", int(fx["omerta"])))
	if fx.has("calor"):
		calor = _clamp_stat(calor + int(fx["calor"]))
		notes.append(_delta_note("Calor", int(fx["calor"])))
	if fx.has("calle"):
		calle = _clamp_stat(calle + int(fx["calle"]))
		notes.append(_delta_note("Calle", int(fx["calle"])))
	if fx.has("caja"):
		caja = max(0, caja + int(fx["caja"]))
		notes.append(_delta_note("Caja", int(fx["caja"])))
	if fx.has("night"):
		night = int(fx["night"])
	if fx.has("flag"):
		set_flag(str(fx["flag"]))
	if fx.has("flags"):
		for flag_name in fx["flags"]:
			set_flag(str(flag_name))
	if fx.has("unflag"):
		set_flag(str(fx["unflag"]), false)
	if fx.has("rel"):
		var rel_fx: Dictionary = fx["rel"]
		for who in rel_fx.keys():
			var key := str(who)
			rel[key] = int(rel.get(key, 0)) + int(rel_fx[who])
	if fx.has("journal"):
		add_journal(str(fx["journal"]))
	if fx.has("journals"):
		for line in fx["journals"]:
			add_journal(str(line))
	return notes


func check_passes(check: Dictionary) -> bool:
	var stat_name := str(check.get("stat", "calle"))
	var need := int(check.get("need", 4))
	var value := get_stat(stat_name)
	# Soft luck: being close still has a chance, being far rarely scrapes through.
	var margin := value - need
	if margin >= 1:
		return true
	if margin == 0:
		return randf() < 0.72
	if margin == -1:
		return randf() < 0.38
	return randf() < 0.12


func get_stat(stat_name: String) -> int:
	match stat_name:
		"respeto":
			return respeto
		"omerta":
			return omerta
		"calor":
			return calor
		"calle":
			return calle
		"caja":
			return caja
		_:
			return int(rel.get(stat_name, 0))


func resolve_ending(kind: String) -> String:
	if kind == "leave":
		if calor >= 7:
			return "end_prison"
		if has_flag("paid_sal") or has_flag("spared_sal"):
			return "end_baker"
		return "end_exile"
	if calor >= 8:
		return "end_prison"
	if has_flag("confessed") or has_flag("talked_hale") or has_flag("sold_rocco") or has_flag("sold_elena"):
		if omerta <= 3:
			return "end_rat"
		return "end_dead"
	if respeto >= 8 and omerta >= 7 and (has_flag("made_truce") or has_flag("trapped_moretti")):
		return "end_king"
	if respeto >= 6 and omerta >= 6 and not has_flag("threatened_lucia"):
		return "end_made"
	return "end_ghost"


func forced_ending() -> String:
	if calor >= 10:
		if omerta <= 3:
			return "end_prison"
		return "end_dead"
	if respeto <= 0 and night >= 2:
		return "end_exile"
	return ""


func has_save() -> bool:
	return FileAccess.file_exists(SAVE_PATH)


func save_game() -> void:
	if not started:
		return
	var data := {
		"player_name": player_name,
		"night": night,
		"beat_id": beat_id,
		"respeto": respeto,
		"omerta": omerta,
		"calor": calor,
		"calle": calle,
		"caja": caja,
		"flags": flags,
		"rel": rel,
		"journal": journal,
		"path_log": path_log,
		"started": started,
	}
	var file := FileAccess.open(SAVE_PATH, FileAccess.WRITE)
	if file:
		file.store_string(JSON.stringify(data))


func load_game() -> bool:
	if not has_save():
		return false
	var file := FileAccess.open(SAVE_PATH, FileAccess.READ)
	if file == null:
		return false
	var parsed: Variant = JSON.parse_string(file.get_as_text())
	if typeof(parsed) != TYPE_DICTIONARY:
		return false
	var data: Dictionary = parsed
	player_name = str(data.get("player_name", "Nico"))
	night = int(data.get("night", 0))
	beat_id = str(data.get("beat_id", "p1"))
	respeto = int(data.get("respeto", 3))
	omerta = int(data.get("omerta", 5))
	calor = int(data.get("calor", 1))
	calle = int(data.get("calle", 2))
	caja = int(data.get("caja", 40))
	flags = data.get("flags", {})
	rel = data.get("rel", rel)
	journal = []
	for line in data.get("journal", []):
		journal.append(str(line))
	path_log = []
	for line in data.get("path_log", []):
		path_log.append(str(line))
	started = true
	return true


func clear_save() -> void:
	if has_save():
		var dir := DirAccess.open("user://")
		if dir:
			dir.remove("omerta_save.json")


func _clamp_stat(value: int) -> int:
	return clampi(value, STAT_MIN, STAT_MAX)


func _delta_note(label: String, delta: int) -> String:
	if delta == 0:
		return ""
	var sign := "+" if delta > 0 else ""
	return "%s %s%d" % [label, sign, delta]
