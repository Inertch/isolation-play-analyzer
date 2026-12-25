# Component E — Architecture Decision Records (ADRs)

Minimum required (Individual): 2 records · **Provided: 3 records.**

## ADR-1: Pretrained CV + Tracking vs. Training a Custom Detector
- **Context (Req IDs):** FR-2, FR-4, NFR-1, NFR-4. Need 10-player + ball tracks within 13 h/week solo capacity.
- **Options:** (A) Pretrained detector + ByteTrack (SportsMOT); (B) Fine-tune a custom NBA detector.
- **Decision:** **Option A.** Eliminates manual dataset labelling and GPU training overhead while meeting O1/O2.
- **Consequences / Cost:** Ball occlusion and motion blur can still cause ID switches; mitigated by interpolation and R-1 response plan.

## ADR-2: Manual 4-Point Homography vs. Automatic Court Detection
- **Context (Req IDs):** FR-1, FR-3, NFR-2. Need deterministic pixel-to-court mapping on static broadcast clips.
- **Options:** (A) 4 user-clicked court points + DLT solver; (B) Automatic court keypoint CNN.
- **Decision:** **Option A.** Delivers <0.01 ft accuracy on calibrated static clips with zero model training risk; explicitly in MVP scope.
- **Consequences / Cost:** Adds ~10 s manual click time per clip; degrades if broadcast camera pans rapidly mid-play.

## ADR-3: Hybrid Tracking JSON + Key Frames vs. Video-Only MLLM
- **Context (Req IDs):** FR-6, FR-7, NFR-2, NFR-3. Prior NBA benchmark shows video-only MLLMs score 29.8% F1 vs. 45.9% with tracking tools.
- **Options:** (A) Structured tracking JSON + selected frames; (B) Raw video frames only (evaluation baseline).
- **Decision:** **Option A.** Directly tests RQ1 and improves factual grounding for SC3.
- **Consequences / Cost:** Adds prompt engineering complexity and incurs both CV runtime and external API token cost.
