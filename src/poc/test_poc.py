"""Automated unittest suite for the PA2 Isolation Play PoC."""
import json
import time
import unittest
import numpy as np

from court_homography import (
    NBA_HALF_COURT_CORNERS_FT,
    compute_homography,
    project_points,
)
from isolation_tracker import (
    FrameState,
    identify_on_ball_pair,
    segment_isolation_phases,
)


def make_broadcast_homography():
    img_corners = np.array(
        [[180.0, 920.0], [1740.0, 920.0], [1360.0, 260.0], [560.0, 260.0]],
        dtype=np.float64,
    )
    return img_corners, compute_homography(img_corners, NBA_HALF_COURT_CORNERS_FT)


def make_isolation_clip(fps: int = 16, duration_s: float = 12.0) -> list[FrameState]:
    frames = []
    n_frames = int(fps * duration_s)
    for i in range(n_frames):
        t = i / fps
        if t < 4.0:
            ox, oy = 25.0 + 1.5 * np.sin(t), 31.0 - 0.3 * t
        elif t < 8.0:
            progress = (t - 4.0) / 4.0
            ox, oy = 25.0 + 2.0 * progress, 29.8 - 17.8 * progress
        else:
            ox, oy = 27.0, 12.0 + 0.4 * (t - 8.0)

        offense = {
            "O1": (ox, oy),
            "O2": (4.0, 6.0),
            "O3": (46.0, 6.0),
            "O4": (6.0, 26.0),
            "O5": (44.0, 26.0),
        }
        defense = {
            "D1": (ox, oy - 2.8),
            "D2": (8.0, 7.0),
            "D3": (42.0, 7.0),
            "D4": (11.0, 24.0),
            "D5": (39.0, 24.0),
        }
        frames.append(
            FrameState(
                timestamp_s=t,
                ball_xy=(ox + 0.8, oy + 0.2),
                offense=offense,
                defense=defense,
            )
        )
    return frames


class TestIsolationPoC(unittest.TestCase):
    def test_01_homography_corner_reprojection(self):
        img_corners, H = make_broadcast_homography()
        mapped = project_points(H, img_corners)
        max_err = float(np.max(np.abs(mapped - NBA_HALF_COURT_CORNERS_FT)))
        self.assertLess(max_err, 0.01)

    def test_02_homography_interior_roundtrip(self):
        _, H = make_broadcast_homography()
        H_inv = np.linalg.inv(H)
        pts = np.array([[25.0, 5.25], [25.0, 23.75], [17.0, 19.0], [33.0, 19.0]])
        recovered = project_points(H, project_points(H_inv, pts))
        max_err = float(np.max(np.linalg.norm(recovered - pts, axis=1)))
        self.assertLess(max_err, 0.01)

    def test_03_on_ball_pair_identification(self):
        clip = make_isolation_clip()
        sample = identify_on_ball_pair(clip[len(clip) // 2])
        self.assertEqual(sample["attacker_id"], "O1")
        self.assertEqual(sample["defender_id"], "D1")
        self.assertLess(sample["ball_dist_ft"], 2.0)
        self.assertLess(sample["defender_gap_ft"], 4.0)

    def test_04_phase_segmentation_timing(self):
        clip = make_isolation_clip(fps=16, duration_s=12.0)
        res = segment_isolation_phases(clip)
        self.assertEqual(res["primary_attacker_id"], "O1")
        self.assertEqual(res["primary_defender_id"], "D1")
        self.assertLessEqual(abs(res["phases"]["attack"][0] - 4.6), 1.0)
        self.assertLessEqual(abs(res["phases"]["finish"][0] - 8.0), 1.0)
        self.assertEqual(res["attacker_match_rate"], 1.0)

    def test_05_json_export_latency(self):
        t0 = time.perf_counter()
        clip = make_isolation_clip(fps=16, duration_s=15.0)
        res = segment_isolation_phases(clip)
        payload = json.dumps(res)
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        self.assertIn("primary_attacker_id", json.loads(payload))
        self.assertLess(elapsed_ms, 500.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
