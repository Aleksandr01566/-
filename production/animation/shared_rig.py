"""Reusable 2D cut-out character animation primitives.

This is the motion layer, not a finished visual character. A renderer/rig adapter
maps these normalized transforms to the approved character's actual artwork.
Angles are degrees; positions are normalized character-canvas units.
"""
from __future__ import annotations
from dataclasses import dataclass, field
from math import sin, cos, pi
from typing import Dict, Mapping

def clamp(v: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, float(v)))

def smooth(t: float) -> float:
    t = clamp(t)
    return t * t * (3.0 - 2.0 * t)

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

@dataclass
class Pose:
    root: Part = field(default_factory=Part)
    torso: Part = field(default_factory=Part)
    head: Part = field(default_factory=Part)
    arm_l: Part = field(default_factory=Part)
    arm_r: Part = field(default_factory=Part)
    forearm_l: Part = field(default_factory=Part)
    forearm_r: Part = field(default_factory=Part)
    leg_l: Part = field(default_factory=Part)
    leg_r: Part = field(default_factory=Part)
    face: Face = field(default_factory=Face)

@dataclass(frozen=True)
class ActingProfile:
    """Per-character style controls; shared clips produce distinct performances."""
    name: str
    idle_bob: float
    head_sway: float
    gesture_scale: float
    gesture_speed: float
    blink_interval: float
    reaction_delay: float
    posture_lean: float = 0.0

PROFILES: Mapping[str, ActingProfile] = {
    "younger": ActingProfile("younger", 0.010, 3.0, 1.18, 1.12, 3.0, 0.05, 1.5),
    "older": ActingProfile("older", 0.004, 1.2, 0.72, 0.82, 4.2, 0.22, -2.0),
}

def idle(t: float, profile: ActingProfile) -> Pose:
    p = Pose()
    p.root.y = profile.idle_bob * sin(2*pi*0.85*t)
    p.torso.angle = profile.posture_lean + 0.6*sin(2*pi*0.22*t)
    p.torso.sy = 1.0 + 0.004*sin(2*pi*0.85*t)
    p.head.angle = profile.head_sway*sin(2*pi*0.31*t)
    phase = t % profile.blink_interval
    if phase < 0.14:
        p.face.blink = sin(pi*phase/0.14)
    return p

def sample_clip(name: str, t: float, profile: ActingProfile) -> Pose:
    """Sample a deterministic, frame-rate-independent acting clip."""
    speed = profile.gesture_speed
    u = max(0.0, t) * speed
    p = idle(t, profile)
    s = profile.gesture_scale
    if name == "idle":
        return p
    if name == "talk":
        p.face.mouth_open = 0.12 + 0.28*(0.5 + 0.5*sin(2*pi*3.7*u))
        p.head.angle += 1.2*sin(2*pi*1.8*u)
        p.arm_r.angle = 4*s*sin(2*pi*0.8*u)
    elif name == "gesture":
        a = smooth(u / 0.28)
        p.arm_r.angle = -42*s*a
        p.forearm_r.angle = -18*s*a
        p.head.angle += 4*a
        p.face.smile = 0.18*a
    elif name == "laugh":
        pulse = sin(2*pi*3.2*u)
        p.root.y -= 0.012*abs(pulse)*s
        p.head.angle += 7*pulse*s
        p.face.mouth_open = 0.8
        p.face.smile = 1.0
        p.face.blink = 0.25*abs(pulse)
    elif name == "surprised":
        a = smooth(u / 0.12)
        p.root.y -= 0.018*a
        p.head.y -= 0.018*a
        p.head.angle -= 5*a
        p.face.mouth_open = 0.95*a
        p.face.brow_left = 1.0*a
        p.face.brow_right = 1.0*a
        p.arm_l.angle = 18*s*a
        p.arm_r.angle = -18*s*a
    elif name == "react":
        # Delayed reaction gives the older character a more deadpan comic beat.
        a = smooth((u - profile.reaction_delay) / 0.18)
        p.head.angle += -8*s*a
        p.face.look_x = 0.65*a
        p.face.brow_right = -0.45*a
    else:
        raise KeyError(f"Unknown clip: {name}")
    return p

def clip_names() -> tuple[str, ...]:
    return ("idle", "talk", "gesture", "laugh", "surprised", "react")
