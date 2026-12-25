"""4-point projective homography mapper for half-court NBA footage.

Maps broadcast image pixel coordinates (x, y) to canonical half-court
coordinates (X, Y) in feet where X in [0, 50] (sideline to sideline)
and Y in [0, 47] (baseline to half-court line).
"""
from __future__ import annotations
import numpy as np


NBA_HALF_COURT_CORNERS_FT = np.array(
    [
        [0.0, 0.0],    # left baseline corner
        [50.0, 0.0],   # right baseline corner
        [50.0, 47.0],  # right half-court corner
        [0.0, 47.0],   # left half-court corner
    ],
    dtype=np.float64,
)


def compute_homography(src_points: np.ndarray, dst_points: np.ndarray) -> np.ndarray:
    """Compute 3x3 homography matrix H using normalized Direct Linear Transform."""
    if src_points.shape != (4, 2) or dst_points.shape != (4, 2):
        raise ValueError("Exactly 4 source and 4 destination 2D points are required.")

    rows = []
    for (x, y), (u, v) in zip(src_points, dst_points):
        rows.append([-x, -y, -1.0, 0.0, 0.0, 0.0, u * x, u * y, u])
        rows.append([0.0, 0.0, 0.0, -x, -y, -1.0, v * x, v * y, v])
    A = np.asarray(rows, dtype=np.float64)
    _, _, vt = np.linalg.svd(A)
    H = vt[-1].reshape(3, 3)
    return H / H[2, 2]


def project_points(H: np.ndarray, points: np.ndarray) -> np.ndarray:
    """Apply homography matrix H to an (N, 2) array of 2D coordinates."""
    pts = np.asarray(points, dtype=np.float64)
    ones = np.ones((pts.shape[0], 1), dtype=np.float64)
    hom = np.hstack([pts, ones])
    projected = (H @ hom.T).T
    return projected[:, :2] / projected[:, 2:3]
