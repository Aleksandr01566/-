"""Named reusable Shurshik animation clips built on the rig pose API."""
from __future__ import annotations
from dataclasses import dataclass
from .rig import ShurshikPose, idle_pose, gesture_pose, smoothstep, mix

@dataclass(frozen=True)
class Clip:
    name: str
    duration: float
    loop: bool = False

CLIPS = {
    "idle": Clip("idle", 3.7, True),
    "point": Clip("point", 0.65),
    "laugh": Clip("laugh", 1.1),
    "startled": Clip("startled", 0.45),
    "smug": Clip("smug", 0.55),
    "talk": Clip("talk", 1.0, True),
}

def sample(name: str, time_seconds: float) -> ShurshikPose:
    """Sample a clip at time_seconds; callers can blend it with locomotion."""
    if name not in CLIPS:
        raise KeyError(f"Unknown clip: {name}")
    clip = CLIPS[name]
    t = max(0.0, float(time_seconds))
    if clip.loop:
        t %= clip.duration
    else:
        t = min(t, clip.duration)
    if name == "idle":
        return idle_pose(t)
    return gesture_pose(name, t / clip.duration)
