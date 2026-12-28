#!/usr/bin/env python3
"""Generate original noir ambience and UI sounds for Omerta."""

from __future__ import annotations

import math
import os
import random
import struct
import wave

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "audio")
RATE = 22050


def clamp(x: float) -> float:
    return max(-1.0, min(1.0, x))


def write_wav(name: str, samples: list[float]) -> None:
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name)
    with wave.open(path, "w") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(RATE)
        frames = b"".join(struct.pack("<h", int(clamp(s) * 32767)) for s in samples)
        wav.writeframes(frames)
    print(name, len(samples) / RATE, "s")


def env(i: int, n: int, attack: float = 0.01, release: float = 0.08) -> float:
    t = i / RATE
    dur = n / RATE
    a = min(1.0, t / attack) if attack > 0 else 1.0
    r = min(1.0, (dur - t) / release) if release > 0 else 1.0
    return max(0.0, min(a, r))


def noise() -> float:
    return random.uniform(-1.0, 1.0)


def lowpass(prev: float, sample: float, alpha: float) -> float:
    return prev + alpha * (sample - prev)


def make_rain(seconds: float = 8.0) -> list[float]:
    n = int(RATE * seconds)
    out = []
    lp = 0.0
    drip_timer = 0
    for i in range(n):
        lp = lowpass(lp, noise(), 0.18)
        hiss = lp * 0.22
        drip = 0.0
        if drip_timer <= 0 and random.random() < 0.012:
            drip_timer = int(RATE * random.uniform(0.04, 0.12))
        if drip_timer > 0:
            drip = math.sin(2 * math.pi * random.uniform(900, 1600) * i / RATE) * 0.08 * (drip_timer / (RATE * 0.12))
            drip_timer -= 1
        rumble = math.sin(2 * math.pi * 48 * i / RATE) * 0.03
        fade = 1.0
        edge = int(RATE * 0.25)
        if i < edge:
            fade = i / edge
        elif i > n - edge:
            fade = (n - i) / edge
        out.append((hiss + drip + rumble) * fade)
    return out


def make_club(seconds: float = 8.0) -> list[float]:
    n = int(RATE * seconds)
    out = []
    lp = 0.0
    for i in range(n):
        lp = lowpass(lp, noise(), 0.04)
        murmur = lp * 0.18
        hum = math.sin(2 * math.pi * 82 * i / RATE) * 0.04
        hum += math.sin(2 * math.pi * 123 * i / RATE) * 0.02
        glass = 0.0
        if i % int(RATE * 1.7) < 80:
            glass = math.sin(2 * math.pi * 1400 * i / RATE) * 0.03 * env(i % int(RATE * 1.7), 80, 0.002, 0.03)
        fade = 1.0
        edge = int(RATE * 0.3)
        if i < edge:
            fade = i / edge
        elif i > n - edge:
            fade = (n - i) / edge
        out.append((murmur + hum + glass) * fade)
    return out


def make_drone(seconds: float = 12.0) -> list[float]:
    n = int(RATE * seconds)
    out = []
    for i in range(n):
        t = i / RATE
        s = math.sin(2 * math.pi * 55 * t) * 0.16
        s += math.sin(2 * math.pi * 82.5 * t) * 0.08
        s += math.sin(2 * math.pi * 110 * t + math.sin(t * 0.4)) * 0.05
        s += math.sin(2 * math.pi * 0.07 * t) * 0.02
        fade = 1.0
        edge = int(RATE * 0.4)
        if i < edge:
            fade = i / edge
        elif i > n - edge:
            fade = (n - i) / edge
        out.append(s * fade)
    return out


def make_dock(seconds: float = 8.0) -> list[float]:
    n = int(RATE * seconds)
    out = []
    lp = 0.0
    for i in range(n):
        lp = lowpass(lp, noise(), 0.08)
        water = lp * 0.2
        creak = math.sin(2 * math.pi * 70 * i / RATE) * 0.03
        foghorn = 0.0
        cycle = i % int(RATE * 6.5)
        if cycle < int(RATE * 0.8):
            foghorn = math.sin(2 * math.pi * 92 * i / RATE) * 0.07 * env(cycle, int(RATE * 0.8), 0.1, 0.3)
        fade = 1.0
        edge = int(RATE * 0.3)
        if i < edge:
            fade = i / edge
        elif i > n - edge:
            fade = (n - i) / edge
        out.append((water + creak + foghorn) * fade)
    return out


def make_click() -> list[float]:
    n = int(RATE * 0.07)
    out = []
    for i in range(n):
        s = noise() * 0.25 * env(i, n, 0.001, 0.05)
        s += math.sin(2 * math.pi * 420 * i / RATE) * 0.12 * env(i, n, 0.001, 0.04)
        out.append(s)
    return out


def make_type() -> list[float]:
    n = int(RATE * 0.035)
    out = []
    for i in range(n):
        s = noise() * 0.18 * env(i, n, 0.0008, 0.02)
        s += math.sin(2 * math.pi * 1800 * i / RATE) * 0.05 * env(i, n, 0.0008, 0.015)
        out.append(s)
    return out


def make_choice() -> list[float]:
    n = int(RATE * 0.16)
    out = []
    for i in range(n):
        s = math.sin(2 * math.pi * 196 * i / RATE) * 0.16 * env(i, n, 0.004, 0.1)
        s += math.sin(2 * math.pi * 294 * i / RATE) * 0.08 * env(i, n, 0.004, 0.1)
        out.append(s)
    return out


def make_sting() -> list[float]:
    n = int(RATE * 1.6)
    out = []
    for i in range(n):
        t = i / RATE
        s = math.sin(2 * math.pi * 110 * t) * 0.18
        s += math.sin(2 * math.pi * 164.8 * t) * 0.1
        s += math.sin(2 * math.pi * 220 * t) * 0.06
        out.append(s * env(i, n, 0.02, 0.7))
    return out


def make_door() -> list[float]:
    n = int(RATE * 0.45)
    out = []
    lp = 0.0
    for i in range(n):
        lp = lowpass(lp, noise(), 0.12)
        thud = math.sin(2 * math.pi * 70 * i / RATE) * 0.22 * env(i, n, 0.005, 0.3)
        out.append((lp * 0.12 + thud) * env(i, n, 0.004, 0.25))
    return out


def main() -> None:
    random.seed(19)
    write_wav("rain.wav", make_rain())
    write_wav("club.wav", make_club())
    write_wav("drone.wav", make_drone())
    write_wav("dock.wav", make_dock())
    write_wav("click.wav", make_click())
    write_wav("type.wav", make_type())
    write_wav("choice.wav", make_choice())
    write_wav("sting.wav", make_sting())
    write_wav("door.wav", make_door())


if __name__ == "__main__":
    main()
