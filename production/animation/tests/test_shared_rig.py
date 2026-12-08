import math
import unittest

from production.animation.shared_rig import PROFILES, clip_names, idle, sample_clip


class SharedRigTests(unittest.TestCase):
    def test_profiles_share_clips_but_differ(self):
        young = sample_clip("gesture", 0.3, PROFILES["younger"])
        old = sample_clip("gesture", 0.3, PROFILES["older"])
        self.assertNotEqual(young.arm_r.angle, old.arm_r.angle)

    def test_every_clip_returns_finite_pose(self):
        for profile in PROFILES.values():
            for clip in clip_names():
                pose = sample_clip(clip, 0.37, profile)
                values = [
                    pose.root.x, pose.root.y, pose.root.angle,
                    pose.torso.angle, pose.head.angle, pose.arm_l.angle,
                    pose.arm_r.angle, pose.leg_l.angle, pose.leg_r.angle,
                    pose.face.mouth_open, pose.face.blink,
                ]
                self.assertTrue(all(math.isfinite(value) for value in values))

    def test_idle_is_repeatable(self):
        first = idle(1.25, PROFILES["younger"])
        second = idle(1.25, PROFILES["younger"])
        self.assertEqual(first.head.angle, second.head.angle)

    def test_walk_and_run_have_limb_motion(self):
        for profile in PROFILES.values():
            for clip in ("walk", "run"):
                pose = sample_clip(clip, 0.17, profile)
                self.assertNotEqual(pose.leg_l.angle, pose.leg_r.angle)

    def test_expression_controls_are_bounded(self):
        for profile in PROFILES.values():
            for clip in clip_names():
                pose = sample_clip(clip, 0.4, profile)
                self.assertGreaterEqual(pose.face.mouth_open, 0.0)
                self.assertLessEqual(pose.face.mouth_open, 1.0)
                self.assertGreaterEqual(pose.face.blink, 0.0)
                self.assertLessEqual(pose.face.blink, 1.0)

    def test_unknown_clip_raises(self):
        with self.assertRaises(KeyError):
            sample_clip("not-a-clip", 0.0, PROFILES["younger"])


if __name__ == "__main__":
    unittest.main()
