# Component C — Risk Register

### Cost & Rate Sources
- **Student rework labor rate:** `$20/h` explicit placeholder assumption.
- **Cloud GPU:** [Google Colab Pro](https://colab.research.google.com/signup) — `$9.99/month` for 100 compute units (rounded to `$10` in formula).
- **MLLM API:** [Google AI Studio Gemini API Pricing](https://aistudio.google.com/docs/pricing) — `$0.75/1M` input tokens & `$3.75/1M` output tokens introductory through Dec 31, 2026; video `~$0.015/min` at 1 FPS.

| ID | Risk (Cause -> Consequence) | Prob. | Impact Calc. | Expected ($) | Trigger & Response Plan | Owner (Role) |
|---|---|---:|---|---:|---|---|
| R-1 | Occlusion/motion blur -> dropped ball tracks or ID switches hurt SC1/SC2 | 0.60 | 20 h × $20 + $10 Colab = **$410** | **$246.00** | *Trigger:* SC1 <80%. *Action:* Linear interpolation + Colab Pro GPU test. | A. Temirlan (CV / ML) |
| R-2 | Ambiguous prompt -> MLLM hallucinates facts beyond JSON, failing SC3 | 0.45 | 12 h × $20 + $20 API = **$260** | **$117.00** | *Trigger:* SC3 <75%. *Action:* Grounded JSON template + rubric audit. | A. Temirlan (AI / Eval) |
| R-3 | API rate limit / Jan 2027 rate hike -> blocks 30-clip evaluation | 0.30 | 8 h × $20 + $25 API = **$185** | **$55.50** | *Trigger:* HTTP 429 or budget cap. *Action:* Cap 1 FPS, cache JSON, retry backoff. | A. Temirlan (Backend) |
| R-4 | Broadcast camera pan mid-play -> static homography drifts >2 ft | 0.35 | 6 h × $20 = **$120** | **$42.00** | *Trigger:* Court drift >2 ft. *Action:* Filter to static camera clips (in scope). | A. Temirlan (Geometry) |
| R-5 | Solo developer delay (illness/exams) -> misses MTR milestone | 0.25 | 10 h × $20 = **$200** | **$50.00** | *Trigger:* >4 h sprint slip. *Action:* Defer Should/Could items (BL-11–BL-14). | A. Temirlan (PM) |
