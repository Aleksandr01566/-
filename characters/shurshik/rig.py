"""Shurshik's reusable 2D character rig data and transform helpers.

This module defines a stable animation interface. It does not pretend that the
approved model-sheet has already been separated into clean artwork layers.
Coordinates are normalized to a 1000x1000 character canvas.
"""
from __future__ import annotations
from dataclasses import dataclass, field
from math import cos, pi, sin
from typing import Dict, Tuple

Vec2 = Tuple[float, float]

@dataclass
class Transform:
    x: float = 0.0
    y: float = 0.0
    rotation: float = 0.0
    scale_x: float = 1.0
    scale_y: float = 1.0

@dataclass
class ShurshikPose:
    root: Transform = field(default_factory=Transform)
    torso: Transform = field(default_factory=Transform)
    head: Transform = field(default_factory=Transform)
    left_arm: Transform = field(default_factory=Transform)
    right_arm: Transform = field(default_factory=Transform)
    left_leg: Transform = field(default_factory=Transform)
    right_leg: Transform = field(default_factory=Transform)
    ears: Tuple[float, float] = (0.0, 0.0)
    brows: Tuple[float, float] = (0.0, 0.0)
    eyes: Dict[str, float] = field(default_factory=lambda: {"blink": 0.0, "look_x": 0.0, "look_y": 0.0})
    mouth: Dict[str, float] = field(default_factory=lambda: {"open": 0.0, "smile": 0.7, "jaw": 0.0})
    tail: Tuple[float, ...] = (0.0, 0.0, 0.0, 0.0, 0.0)

# Approximate pivot locations on a normalized model canvas. These are rig
# guides, not a substitute for tracing the approved silhouette.
PIVOTS: Dict[str, Vec2] = {
    "root": (0.50, 0.88), "torso": (0.50, 0.66), "head": (0.50, 0.34),
    "left_shoulder": (0.36, 0.57), "right_shoulder": (0.64, 0.57),
    "left_hip": (0.43, 0.80), "right_hip": (0.57, 0.80),
    "tail_base": (0.69, 0.69),
}

def clamp(v: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, float(v)))

def smoothstep(t: float) -> float:
    t = clamp(t, 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)

def mix(a: float, b: float, t: float) -> float:
    return a + (b - a) * t

def idle_pose(seconds: float) -> ShurshikPose:
    """Subtle breathing, blinking and secondary tail motion."""
    t = float(seconds)
    p = ShurshikPose()
    p.root.y = 0.004 * sin(2*pi*1.1*t)
    p.torso.scale_y = 1.0 + 0.006 * sin(2*pi*0.7*t)
    p.head.rotation = 1.2 * sin(2*pi*0.32*t)
    p.ears = (1.8*sin(2*pi*0.55*t+0.4), 1.5*sin(2*pi*0.55*t))
    # Short periodic blink with a soft close/open envelope.
    phase = (t % 3.7)
    if phase < 0.16:
        p.eyes["blink"] = sin(pi * phase / 0.16)
    p.tail = tuple(5.0*sin(2*pi*0.55*t - i*0.34) for i in range(5))
    return p

def gesture_pose(name: str, progress: float = 1.0) -> ShurshikPose:
    """Reusable acting accents. progress is normalized 0..1."""
    u = smoothstep(progress)
    p = ShurshikPose()
    if name == "point":
        p.right_arm.rotation = mix(0, -48, u)
        p.left_arm.rotation = mix(0, 22, u)
        p.head.rotation = mix(0, -4, u)
        p.mouth["smile"] = 0.95
    elif name == "laugh":
        p.root.y = -0.018 * sin(pi*u)
        p.head.rotation = 8 * sin(4*pi*u)
        p.mouth.update(open=0.9, smile=1.0)
        p.eyes["blink"] = 0.35
        p.tail = tuple(10*sin(6*pi*u-i*.4) for i in range(5))
    elif name == "startled":
        p.head.y = -0.025*u
        p.head.rotation = -7*u
        p.ears = (-18*u, -18*u)
        p.mouth.update(open=1.0, smile=0.0)
        p.eyes["blink"] = 0.0
        p.eyes["look_y"] = -0.5*u
        p.tail = tuple(-14*u for _ in range(5))
    elif name == "smug":
        p.head.rotation = -3*u
        p.brows = (12*u, -8*u)
        p.mouth.update(open=0.12, smile=1.0)
        p.eyes["blink"] = 0.18*u
        p.right_arm.rotation = -12*u
    elif name == "talk":
        p.mouth["open"] = 0.25 + 0.35*(0.5 + 0.5*sin(2*pi*4*progress))
        p.head.rotation = 1.5*sin(2*pi*2*progress)
    else:
        raise KeyError(f"Unknown Shurshik gesture: {name}")
    return p

def tail_chain(base_angle: float, bend: float, count: int = 5):
    """Return joint angles with damped follow-through from tail base to tip."""
    if count < 2:
        raise ValueError("tail chain needs at least two joints")
    return tuple(base_angle + bend * (i/(count-1))**1.35 for i in range(count))
