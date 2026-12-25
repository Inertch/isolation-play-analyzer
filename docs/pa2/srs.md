# Component A — Software Requirements Specification (SRS)

Author: Askaruly Temirlan (SE-2402, Individual Project)  
Minimum required (Individual): 8 FR + 2 NFR · **Provided: 10 FR + 4 NFR**

| ID | Requirement | Type | Priority | Pass/Fail Acceptance Criterion | Test ID |
|---|---|---|---|---|---|
| FR-1 | Ingest single-camera 10–20 s MP4 broadcast clip with 4 user-clicked court points | Functional | Must | Rejects clips <10 s or >20 s; accepts 4 non-collinear `(x, y)` clicks and saves calibration JSON | T-01 |
| FR-2 | Detect and track 10 players and basketball per frame using pretrained models | Functional | Must | Outputs track IDs and bboxes for >=90% of visible player frames on the 30-clip evaluation set | T-02 |
| FR-3 | Transform image pixel coordinates to canonical half-court feet via DLT homography | Functional | Must | Corner reprojection error <0.01 ft and interior roundtrip error <0.01 ft on calibrated points | T-03 |
| FR-4 | Identify on-ball attacker and nearest on-ball defender via frame voting | Functional | Must | Correctly identifies primary attacker and defender in >=80% of 30 hand-labelled clips (SC1) | T-04 |
| FR-5 | Segment isolation possession into `setup`, `attack`, and `finish` phases | Functional | Must | Key phase transitions placed within <=1.0 s of manual labels in >=70% of clips (SC2) | T-05 |
| FR-6 | Serialize tracking coordinates, matchup pair, and phase timeline to structured JSON | Functional | Must | Validates cleanly against schema with keys `phases`, `attacker`, `defender`, and `off_ball` | T-06 |
| FR-7 | Compose prompt with structured JSON + key frames and call MLLM API | Functional | Must | Returns 3-part breakdown (attacker, defender, rest of court) with non-empty text for 100% of valid inputs | T-07 |
| FR-8 | Render annotated MP4 video overlaying track IDs, on-ball pair, and phase label | Functional | Must | Produces playable H.264 MP4 matching input duration (±0.2 s) with visible overlay boxes | T-08 |
| FR-9 | Run 30-clip evaluation harness comparing hybrid pipeline vs. video-only baseline | Functional | Should | Generates CSV summary containing SC1–SC4 metrics and paired baseline delta scores | T-09 |
| FR-10 | Export standalone Markdown/HTML report bundling key frames and written breakdown | Functional | Could | Saves self-contained report file opening cleanly in a browser with all 3 breakdown sections | T-10 |
| NFR-1 | End-to-end processing latency per 10–20 s clip on development computer | Performance | Must | Total elapsed time <180 s (3 min) for 100% of test clips in evaluation run (SC4) | T-11 |
| NFR-2 | Factual correctness of 3-part written breakdown against rubric | Quality | Must | >=75% of factual statements scored correct and strictly greater than video-only baseline (SC3) | T-12 |
| NFR-3 | Resilience to external MLLM API rate limits or transient timeouts | Reliability | Should | Applies capped exponential backoff (3 retries) and preserves cached tracking JSON on failure | T-13 |
| NFR-4 | Privacy & depersonalisation compliance for basketball footage | Legal | Should | Stores zero player names, biographies, or biometric face templates; anonymous track IDs only | T-14 |
