import math
import unittest

from characters.shurshik.rig import idle_pose, gesture_pose, tail_chain
from characters.shurshik.animations import CLIPS, sample

class ShurshikRigTests(unittest.TestCase):
    def test_all_clips_are_registered_and_sampleable(self):
        for name in CLIPS:
            pose = sample(name, 0.2)
            self.assertIsNotNone(pose)

    def test_idle_pose_is_finite(self):
        for t in (0.0, 0.25, 1.0, 3.7, 100.0):
            pose = idle_pose(t)
            values = [pose.root.y, pose.torso.scale_y, pose.head.rotation, *pose.tail]
            self.assertTrue(all(math.isfinite(v) for v in values))

    def test_tail_chain_has_follow_through(self):
        angles = tail_chain(10.0, 20.0, 5)
        self.assertEqual(len(angles), 5)
        self.assertAlmostEqual(angles[0], 10.0)
        self.assertAlmostEqual(angles[-1], 30.0)
        self.assertTrue(all(a <= b for a, b in zip(angles, angles[1:])))

    def test_unknown_clip_fails_loudly(self):
        with self.assertRaises(KeyError):
            sample("not_a_clip", 0.0)

    def test_gesture_progress_is_clamped(self):
        low = gesture_pose("point", -1.0)
        high = gesture_pose("point", 2.0)
        self.assertEqual(low.right_arm.rotation, 0.0)
        self.assertAlmostEqual(high.right_arm.rotation, -48.0)

if __name__ == "__main__":
    unittest.main()
