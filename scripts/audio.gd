extends Node

var muted: bool = false
var current_bed: String = ""

var bed_a: AudioStreamPlayer
var bed_b: AudioStreamPlayer
var sfx: AudioStreamPlayer
var type_player: AudioStreamPlayer
var using_a: bool = true

var streams: Dictionary = {}


func _ready() -> void:
	bed_a = _player(-8.0)
	bed_b = _player(-8.0)
	sfx = _player(-4.0)
	type_player = _player(-14.0)
	for name in ["rain", "club", "drone", "dock", "click", "type", "choice", "sting", "door"]:
		var path := "res://assets/audio/%s.wav" % name
		if ResourceLoader.exists(path):
			var stream = load(path)
			if stream is AudioStreamWAV and name in ["rain", "club", "drone", "dock"]:
				stream.loop_mode = AudioStreamWAV.LOOP_FORWARD
				stream.loop_begin = 0
				stream.loop_end = int(stream.get_length() * stream.mix_rate)
			streams[name] = stream


func play_title() -> void:
	_crossfade("drone")
	play_sfx("door")


func play_for_beat(face: String, location: String) -> void:
	var loc := location.to_lower()
	if "muelle" in loc:
		_crossfade("dock")
	elif face in ["club", "don", "elena"] or "club" in loc or "social" in loc:
		_crossfade("club")
	elif face in ["lluvia", "calle", "rocco", "hale"] or "calle" in loc or "mulberry" in loc or "cafe" in loc:
		_crossfade("rain")
	elif face in ["sal", "lucia"] or "panader" in loc:
		_crossfade("club")
	else:
		_crossfade("drone")


func play_sfx(name: String) -> void:
	if muted or not streams.has(name):
		return
	sfx.stream = streams[name]
	sfx.play()


func play_type() -> void:
	if muted or not streams.has("type"):
		return
	if type_player.playing:
		return
	type_player.stream = streams["type"]
	type_player.pitch_scale = randf_range(0.92, 1.08)
	type_player.play()


func toggle_mute() -> bool:
	muted = not muted
	var vol := -80.0 if muted else 0.0
	AudioServer.set_bus_volume_db(AudioServer.get_bus_index("Master"), vol)
	return muted


func stop_beds() -> void:
	bed_a.stop()
	bed_b.stop()
	current_bed = ""


func _crossfade(name: String) -> void:
	if muted or not streams.has(name):
		return
	if current_bed == name:
		var active := bed_a if using_a else bed_b
		if not active.playing:
			active.stream = streams[name]
			active.play()
		return
	var incoming := bed_b if using_a else bed_a
	var outgoing := bed_a if using_a else bed_b
	incoming.stream = streams[name]
	incoming.volume_db = -28.0
	incoming.play()
	var tween := create_tween()
	tween.tween_property(incoming, "volume_db", -8.0, 0.8)
	if outgoing.playing:
		tween.parallel().tween_property(outgoing, "volume_db", -36.0, 0.8)
		tween.tween_callback(outgoing.stop)
	using_a = not using_a
	current_bed = name


func _player(volume_db: float) -> AudioStreamPlayer:
	var player := AudioStreamPlayer.new()
	player.volume_db = volume_db
	add_child(player)
	return player
