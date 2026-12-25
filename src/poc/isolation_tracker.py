"""Isolation-play analyzer PoC: role identification and phase segmentation.

Operates on frame-level court coordinates (in feet) produced by Detection &
Tracking + Court Homography components.
"""
from __future__ import annotations
from dataclasses import dataclass, asdict
from typing import List, Dict, Any
import numpy as np


BASKET_FT = np.array([25.0, 5.25], dtype=np.float64)
THREE_POINT_RADIUS_FT = 23.75


@dataclass
class FrameState:
    timestamp_s: float
    ball_xy: tuple[float, float]
    offense: dict[str, tuple[float, float]]  # track_id -> (X, Y)
    defense: dict[str, tuple[float, float]]  # track_id -> (X, Y)


def identify_on_ball_pair(
    frame: FrameState, max_ball_dist_ft: float = 5.0
) -> dict[str, Any]:
    """Identify the on-ball attacker and nearest on-ball defender."""
    ball = np.asarray(frame.ball_xy, dtype=np.float64)

    attacker_id, min_ball_dist = None, float("inf")
    for pid, xy in frame.offense.items():
        d = float(np.linalg.norm(np.asarray(xy) - ball))
        if d < min_ball_dist:
            min_ball_dist = d
            attacker_id = pid

    if attacker_id is None or min_ball_dist > max_ball_dist_ft:
        return {"attacker_id": None, "defender_id": None, "ball_dist_ft": round(min_ball_dist, 3)}

    attacker_xy = np.asarray(frame.offense[attacker_id], dtype=np.float64)
    defender_id, min_def_dist = None, float("inf")
    for pid, xy in frame.defense.items():
        d = float(np.linalg.norm(np.asarray(xy) - attacker_xy))
        if d < min_def_dist:
            min_def_dist = d
            defender_id = pid

    return {
        "attacker_id": attacker_id,
        "defender_id": defender_id,
        "ball_dist_ft": round(min_ball_dist, 3),
        "defender_gap_ft": round(min_def_dist, 3),
    }


def segment_isolation_phases(frames: List[FrameState]) -> Dict[str, Any]:
    """Split a clip into setup, attack, and finish phases via basket distance."""
    if not frames:
        raise ValueError("Frame list cannot be empty.")

    pairs = [identify_on_ball_pair(f) for f in frames]
    # Majority vote for primary isolation matchup
    attacker_votes: dict[str, int] = {}
    defender_votes: dict[str, int] = {}
    for p in pairs:
        if p["attacker_id"]:
            attacker_votes[p["attacker_id"]] = attacker_votes.get(p["attacker_id"], 0) + 1
        if p["defender_id"]:
            defender_votes[p["defender_id"]] = defender_votes.get(p["defender_id"], 0) + 1

    primary_attacker = max(attacker_votes, key=attacker_votes.get) if attacker_votes else None
    primary_defender = max(defender_votes, key=defender_votes.get) if defender_votes else None

    attack_start_s = None
    finish_start_s = None
    attacker_dists = []

    for f in frames:
        if primary_attacker and primary_attacker in f.offense:
            pos = np.asarray(f.offense[primary_attacker], dtype=np.float64)
            dist = float(np.linalg.norm(pos - BASKET_FT))
            attacker_dists.append((f.timestamp_s, dist))
            if attack_start_s is None and dist < THREE_POINT_RADIUS_FT - 1.5:
                attack_start_s = f.timestamp_s

    if attacker_dists:
        # Finish phase begins at minimum distance to rim (shot / layup / kick-out)
        finish_start_s = min(attacker_dists, key=lambda t: t[1])[0]
        if attack_start_s is None:
            attack_start_s = frames[0].timestamp_s

    return {
        "primary_attacker_id": primary_attacker,
        "primary_defender_id": primary_defender,
        "phases": {
            "setup": [round(frames[0].timestamp_s, 2), round(attack_start_s, 2)],
            "attack": [round(attack_start_s, 2), round(finish_start_s, 2)],
            "finish": [round(finish_start_s, 2), round(frames[-1].timestamp_s, 2)],
        },
        "frame_count": len(frames),
        "attacker_match_rate": round(
            attacker_votes.get(primary_attacker, 0) / len(frames), 4
        ) if primary_attacker else 0.0,
    }
