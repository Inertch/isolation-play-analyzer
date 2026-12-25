# Component F — Proof of Concept Report

- **Source code:** `src/poc/court_homography.py`, `src/poc/isolation_tracker.py`, `src/poc/test_poc.py`
- **Run command:** `python3 src/poc/test_poc.py`

## Technical Question
Can 4-point DLT homography, nearest-neighbor on-ball pairing, and basket-distance phase segmentation execute accurately and well inside the 180 s latency budget on CPU for a 16 FPS isolation clip?

## Pass Condition
- Corner reprojection error `< 0.01 ft`
- On-ball attacker/defender matchup accuracy `>= 80%`
- Phase timing drift `<= 1.0 s`
- Structured JSON analysis latency `< 500 ms`

## Measured Result — PASS
- **Automated tests:** `5 / 5` Python `unittest` cases passed in `0.015 s` (`OK`)
- **Max corner reprojection error:** `6.53e-11 ft`
- **Primary matchup (`O1 / D1`):** `100.0%` match rate across `192` frames (12 s @ 16 FPS)
- **Phase timeline:** `setup [0.00, 4.56] s`, `attack [4.56, 8.00] s`, `finish [8.00, 11.94] s` (`0.04 s` drift)
- **Structured analysis + JSON export latency:** `5.22 ms` CPU

## Effect on Design & Plan
Core geometric mapping and phase rules are validated with >99.9% latency headroom under SC4. Because tests used synthetic coordinates, **Sprint 1** prioritizes benchmarking real broadcast occlusions and ball-track recovery (R-1) on the 30 hand-labelled clips.
