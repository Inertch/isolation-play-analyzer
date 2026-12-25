# Component H — Traceability Table

All **14 requirements** map to a backlog item, an architecture container, and a test ID. Zero empty cells; zero orphan components.

| Req ID | Backlog ID | Architecture Container | Test ID | Verification Method |
|---|---|---|---|---|
| FR-1 | BL-01 | `cli_ui_app` | T-01 | Unit test on duration guard & 4-pt JSON |
| FR-2 | BL-03 | `tracking_engine` | T-02 | Detection coverage check across 30 clips |
| FR-3 | BL-02 | `court_homography` | T-03 | PoC `test_01`, `test_02` (<0.01 ft) |
| FR-4 | BL-05 | `isolation_tracker` | T-04 | PoC `test_03` + 30-clip SC1 benchmark |
| FR-5 | BL-06 | `isolation_tracker` | T-05 | PoC `test_04` + 30-clip SC2 timing check |
| FR-6 | BL-04 | `local_store` | T-06 | PoC `test_05` JSON schema roundtrip |
| FR-7 | BL-07 | `report_composer` | T-07 | Integration test verifying 3-part output |
| FR-8 | BL-08 | `cli_ui_app` | T-08 | MP4 duration & overlay frame check |
| FR-9 | BL-11 | `local_store` | T-09 | Evaluation CSV (hybrid vs. baseline) |
| FR-10 | BL-14 | `cli_ui_app` | T-10 | Browser render check on HTML report |
| NFR-1 | BL-09 | All pipeline containers | T-11 | Wall-clock timer <180 s per clip (SC4) |
| NFR-2 | BL-10 | `report_composer` | T-12 | Rubric scoring >=75% > baseline (SC3) |
| NFR-3 | BL-12 | `report_composer` | T-13 | Simulated HTTP 429 retry/cache test |
| NFR-4 | BL-13 | `local_store` | T-14 | Export audit confirming zero PII/names |
