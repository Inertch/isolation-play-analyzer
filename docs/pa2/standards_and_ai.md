# Component I — Standards Mapping, National Check & AI Use Statement

## 1. Standards Mapping
- **ISO/IEC/IEEE 29148:2018 (Requirements Engineering):** Public overview ([standards.ieee.org/standard/29148-2018.html](https://standards.ieee.org/standard/29148-2018.html)). Verifiability, consistency, and feasibility clauses map directly to pass/fail acceptance criteria in `FR-1`–`FR-10` and numeric thresholds in `NFR-1`–`NFR-4`.
- **ISO/IEC/IEEE 42010:2022 (Architecture Description):** Public overview ([quality.arc42.org/standards/iso-42010](https://quality.arc42.org/standards/iso-42010)). Stakeholder concerns are addressed across four views (Context, Container, Sequence, ER Data Model) in `docs/pa2/architecture/README.md`, with rationale recorded in `ADR-1`–`ADR-3`.

## 2. National Requirements Check
Reviewed against **Law of the Republic of Kazakhstan No. 94-V of 21 May 2013 "On Personal Data and Their Protection"** ([natlex.ilo.org](https://natlex.ilo.org/dyn/natlex2/r/natlex/fe/details?p3_isn=96710)).
- System processes public broadcast clips only, assigns anonymous track IDs (`O1`–`O5`, `D1`–`D5`), and stores zero player names or biometric templates (`NFR-4`).

## 3. AI Use Statement
Generative AI tools were used during PA2 preparation to structure documentation against the rubric, and scaffold synthetic unit tests for the PoC. All project scope decisions, research questions, success criteria, architecture trade-offs, quantitative PoC test runs, and cited source verifications were reviewed and confirmed directly.

## 4. Declaration 
I confirm that this PA2 package represents my own independent work (individual project, no team), that all third-party sources and AI tool usage are disclosed above, and that I can explain every component during the 5-minute design review.

Askaruly Temirlan (SE-2402)
