import runpy
import tempfile
import unittest
from pathlib import Path

import cv2
import numpy as np

import index4
import simple


class KeyframesTest(unittest.TestCase):
    def test_shot_detection_and_file_round_trip(self):
        mini = runpy.run_path("get-mini-video-keyframes.py")
        ids = runpy.run_path("get-keyframes-ids.py")
        frames = [np.full((32, 32, 3), v, np.uint8) for v in (0, 5, 6, 200, 205)]
        self.assertEqual(simple.detect_shot_boundaries(frames), [3])
        bounds = mini["detect_shot_boundaries"](frames)
        self.assertEqual(bounds, [3])
        keys, numbers = mini["extract_keyframes"](frames, bounds)
        self.assertEqual(numbers, [1])
        np.testing.assert_array_equal(keys[0], simple.extract_keyframes(frames, bounds)[0])
        with tempfile.TemporaryDirectory() as folder:
            mini["save_keyframes"](keys, numbers, folder)
            self.assertEqual(ids["extract_numbers"](folder), [1])
            self.assertEqual(index4.extract_numbers(folder), [1])
            saved = cv2.imread(str(Path(folder, "keyframe_000001.jpg")))
            np.testing.assert_array_equal(saved, frames[1])
