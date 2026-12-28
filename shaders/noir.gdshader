shader_type canvas_item;

uniform float grain_amount = 0.08;
uniform float vignette_amount = 0.62;
uniform float time_seed = 0.0;

float hash(vec2 p) {
	return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453);
}

void fragment() {
	vec2 uv = UV;
	float dist = distance(uv, vec2(0.5, 0.52));
	float vig = smoothstep(0.38, 0.95, dist);
	float g = hash(uv * vec2(1280.0, 720.0) + vec2(time_seed, time_seed * 1.7));
	float alpha = vig * vignette_amount + abs(g - 0.5) * grain_amount;
	COLOR = vec4(0.02, 0.015, 0.01, clamp(alpha, 0.0, 0.78));
}
