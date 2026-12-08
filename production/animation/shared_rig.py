"""Reusable, deterministic 2D cut-out animation primitives.

The motion layer is character-agnostic. A renderer maps normalized part transforms
and facial controls to each character's own layered artwork and pivot map.
Angles are degrees; translations are normalized canvas units.
"""
from __future__ import annotations
from dataclasses import dataclass, field
from math import pi, sin
from typing import Mapping


def clamp(value: float, low: float = 0.0, high: float = 1.0) -> float:
    return max(low, min(high, float(value)))


def smooth(value: float) -> float:
    value = clamp(value)
    return value * value * (3.0 - 2.0 * value)


def ease_out(value: float) -> float:
    value = clamp(value)
    return 1.0 - (1.0 - value) ** 3


@dataclass
class Part:
    x: float = 0.0
    y: float = 0.0
    angle: float = 0.0
    sx: float = 1.0
    sy: float = 1.0


@dataclass
class Face:
    blink: float = 0.0
    look_x: float = 0.0
    look_y: float = 0.0
    brow_left: float = 0.0
    brow_right: float = 0.0
    mouth_open: float = 0.0
    smile: float = 0.0
    cheek: float = 0.0


@dataclass
class Pose:
    root: Part = field(default_factory=Part)
    torso: Part = field(default_factory=Part)
    head: Part = field(default_factory=Part)
    arm_l: Part = field(default_factory=Part)
    arm_r: Part = field(default_factory=Part)
    forearm_l: Part = field(default_factory=Part)
    forearm_r: Part = field(default_factory=Part)
    hand_l: Part = field(default_factory=Part)
    hand_r: Part = field(default_factory=Part)
    leg_l: Part = field(default_factory=Part)
    leg_r: Part = field(default_factory=Part)
    foot_l: Part = field(default_factory=Part)
    foot_r: Part = field(default_factory=Part)
    face: Face = field(default_factory=Face)


@dataclass(frozen=True)
class ActingProfile:
    """Per-character acting parameters; clips remain shared."""
    name: str
    idle_bob: float
    head_sway: float
    gesture_scale: float
    gesture_speed: float
    blink_interval: float
    reaction_delay: float
    posture_lean: float = 0.0
    walk_amplitude: float = 22.0
    walk_bob: float = 0.012
    arm_swing: float = 18.0
    head_lag: float = 0.16


PROFILES: Mapping[str, ActingProfile] = {
    "younger": ActingProfile("younger", 0.010, 3.0, 1.18, 1.12, 3.0, 0.05, 1.5,
                             walk_amplitude=27.0, walk_bob=0.016, arm_swing=23.0, head_lag=0.10),
    "older": ActingProfile("older", 0.004, 1.2, 0.72, 0.82, 4.2, 0.22, -2.0,
                           walk_amplitude=17.0, walk_bob=0.009, arm_swing=12.0, head_lag=0.24),
}


def _blink(t: float, interval: float) -> float:
    phase = t % interval
    if phase < 0.055:
        return smooth(phase / 0.055)
    if phase < 0.12:
        return 1.0 - smooth((phase - 0.055) / 0.065)
    return 0.0


def idle(t: float, profile: ActingProfile) -> Pose:
    p = Pose()
    p.root.y = profile.idle_bob * sin(2 * pi * 0.85 * t)
    p.torso.angle = profile.posture_lean + 0.6 * sin(2 * pi * 0.22 * t)
    p.torso.sy = 1.0 + 0.004 * sin(2 * pi * 0.85 * t)
    p.head.angle = profile.head_sway * sin(2 * pi * 0.31 * t)
    p.face.blink = _blink(t, profile.blink_interval)
    return p


def _walk(t: float, profile: ActingProfile, running: bool = False) -> Pose:
    p = idle(t, profile)
    frequency = 2.15 if not running else 3.25
    amplitude = profile.walk_amplitude * (1.0 if not running else 1.28)
    phase = 2 * pi * frequency * max(0.0, t)
    stride = sin(phase)
    opposite = sin(phase + pi)
    p.root.y -= profile.walk_bob * abs(sin(phase))
    p.root.x = (0.08 if running else 0.035) * sin(phase * 0.5)
    p.torso.angle += 1.8 * stride
    p.head.angle -= profile.head_lag * amplitude * stride
    p.leg_l.angle = amplitude * stride
    p.leg_r.angle = amplitude * opposite
    p.foot_l.angle = -0.32 * p.leg_l.angle
    p.foot_r.angle = -0.32 * p.leg_r.angle
    p.arm_l.angle = -profile.arm_swing * stride
    p.arm_r.angle = -profile.arm_swing * opposite
    p.forearm_l.angle = 7.0 + 0.18 * p.arm_l.angle
    p.forearm_r.angle = 7.0 + 0.18 * p.arm_r.angle
    return p


def sample_clip(name: str, t: float, profile: ActingProfile) -> Pose:
    """Sample a named clip at time t. Deterministic and frame-rate independent."""
    t = max(0.0, float(t))
    u = t * profile.gesture_speed
    p = idle(t, profile)
    scale = profile.gesture_scale

    if name == "idle":
        return p
    if name == "walk":
        return _walk(t, profile)
    if name == "run":
        return _walk(t, profile, running=True)
    if name == "talk":
        p.face.mouth_open = 0.12 + 0.28 * (0.5 + 0.5 * sin(2 * pi * 3.7 * u))
        p.head.angle += 1.2 * sin(2 * pi * 1.8 * u)
        p.arm_r.angle = 4 * scale * sin(2 * pi * 0.8 * u)
        p.hand_r.angle = -5 * sin(2 * pi * 0.8 * u)
    elif name == "gesture":
        amount = ease_out(u / 0.28)
        p.arm_r.angle = -42 * scale * amount
        p.forearm_r.angle = -18 * scale * amount
        p.hand_r.angle = -12 * amount
        p.head.angle += 4 * amount
        p.face.smile = 0.18 * amount
    elif name == "point":
        amount = smooth(u / 0.16)
        p.arm_r.angle = -58 * scale * amount
        p.forearm_r.angle = -34 * scale * amount
        p.hand_r.angle = -4 * amount
        p.head.angle += 7 * amount
        p.face.look_x = 0.75 * amount
    elif name == "laugh":
        pulse = sin(2 * pi * 3.2 * u)
        p.root.y -= 0.012 * abs(pulse) * scale
        p.torso.angle += 3.0 * pulse * scale
        p.head.angle += 7 * pulse * scale
        p.face.mouth_open = 0.8
        p.face.smile = 1.0
        p.face.blink = max(p.face.blink, 0.25 * abs(pulse))
    elif name == "surprised":
        amount = smooth(u / 0.12)
        p.root.y -= 0.018 * amount
        p.head.y -= 0.018 * amount
        p.head.angle -= 5 * amount
        p.face.mouth_open = 0.95 * amount
        p.face.brow_left = amount
        p.face.brow_right = amount
        p.arm_l.angle = 18 * scale * amount
        p.arm_r.angle = -18 * scale * amount
    elif name == "react":
        amount = smooth((u - profile.reaction_delay) / 0.18)
        p.head.angle += -8 * scale * amount
        p.face.look_x = 0.65 * amount
        p.face.brow_right = -0.45 * amount
    elif name == "turn":
        amount = smooth(u / 0.42)
        p.torso.angle += 24 * scale * amount
        p.head.angle -= 12 * scale * amount
        p.head.x += 0.025 * amount
        p.face.look_x = 0.8 * amount
    elif name == "look":
        amount = smooth(u / 0.18)
        p.head.angle += 9 * scale * amount
        p.face.look_x = -0.85 * amount
        p.face.brow_left = 0.25 * amount
    elif name == "fall":
        amount = smooth(u / 0.48)
        p.root.y += 0.16 * amount
        p.root.angle += 78 * amount
        p.arm_l.angle -= 62 * amount
        p.arm_r.angle += 62 * amount
        p.leg_l.angle += 30 * amount
        p.leg_r.angle -= 24 * amount
        p.face.mouth_open = 0.75 * amount
    elif name == "recover":
        amount = smooth(u / 0.55)
        settle = 1.0 - amount
        p.root.y += 0.12 * settle
        p.root.angle -= 68 * settle
        p.head.angle += 8 * settle
    else:
        raise KeyError(f"Unknown clip: {name}")
    return p


def clip_names() -> tuple[str, ...]:
    return ("idle", "walk", "run", "talk", "gesture", "point", "laugh",
            "surprised", "react", "turn", "look", "fall", "recover")
