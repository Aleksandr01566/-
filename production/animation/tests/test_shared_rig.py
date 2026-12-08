import math
import unittest
from production.animation.shared_rig import PROFILES, idle, sample_clip, clip_names

class SharedRigTests(unittest.TestCase):
    def test_profiles_share_clips_but_differ(self):
        young = sample_clip("gesture", 0.3, PROFILES["younger"])
        old = sample_clip("gesture", 0.3, PROFILES["older"])
        self.assertNotEqual(young.arm_r.angle, old.arm_r.angle)

    def test_every_clip_returns_finite_pose(self):
        for profile in PROFILES.values():
            for clip in clip_names():
                pose = sample_clip(clip, 0.37, profile)
                values = [pose.root.x, pose.root.y, pose.head.angle,
                          pose.arm_r.angle, pose.face.mouth_open,
                          pose.face.blink]
                self.assertTrue(all(math.isfinite(v) for v in values))

    def test_idle_is_repeatable(self):
        a = idle(1.25, PROFILES["younger"])
        b = idle(1.25, PROFILES["younger"])
        self.assertEqual(a.head.angle, b.head.angle)

    def test_unknown_clip_raises(self):
        with self.assertRaises(KeyError):
            sample_clip("unknown", 0.0, PROFILES["younger"])

if __name__ == "__main__":
    unittest.main()
