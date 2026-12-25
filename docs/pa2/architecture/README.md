# Component D — Architecture Diagrams

Component names match `src/poc/` and `docs/pa2/traceability.md`.

## 1. C4 System Context Diagram

```mermaid
flowchart LR
    U["Coach / Analyst<br/>[User]"] -->|"MP4 clip + 4 court pts"| S["Isolation Play Analyzer<br/>[Offline Python System]"]
    S -->|"Annotated MP4 + 3-part report"| U
    S -->|"Structured JSON + key frames"| M["Multimodal LLM API<br/>[External Cloud Service]"]
    M -->|"3-part written breakdown"| S
```

## 2. C4 Container Diagram (`tracking_engine` = Riskiest Component, R-1)

```mermaid
flowchart TB
    U["Coach / Analyst [User]"]
    subgraph SYS["Isolation Play Analyzer (Python 3)"]
        CLI["cli_ui_app [CLI / Local UI]"]
        TRK["tracking_engine [CV + ByteTrack]<br/>RISKIEST (R-1)"]
        HOM["court_homography [NumPy DLT]"]
        ISO["isolation_tracker [Python Rules]"]
        STR["local_store [JSON + MP4]"]
        CMP["report_composer [Prompt Builder]"]
    end
    API["Multimodal LLM API [External]"]

    U -->|"clip + 4 pts"| CLI
    CLI -->|"frames"| TRK
    TRK -->|"pixel tracks"| HOM
    HOM -->|"court (X, Y ft)"| ISO
    ISO -->|"save JSON"| STR
    CLI <-->|"read / write"| STR
    ISO -->|"structured data"| CMP
    CMP -->|"JSON + frames"| API
    API -->|"breakdown text"| CMP

    style TRK fill:#FEF2F2,stroke:#B91C1C,stroke-width:2.5px,color:#B91C1C
```

## 3. UML Sequence Diagram (End-to-End Core Scenario)

```mermaid
sequenceDiagram
    actor User
    participant cli_ui_app
    participant tracking_engine
    participant court_homography
    participant isolation_tracker
    participant MLLM_API

    User->>cli_ui_app: Submit 10–20 s clip + 4 court points
    cli_ui_app->>tracking_engine: Detect & track players + ball
    tracking_engine->>court_homography: Project bbox feet (px)
    court_homography->>isolation_tracker: Court coords (X, Y ft)
    isolation_tracker->>MLLM_API: Structured JSON + key frames
    MLLM_API-->>cli_ui_app: 3-part written breakdown
    cli_ui_app-->>User: Annotated MP4 + report (<180 s)
```

## 4. Data Model (ER Diagram)

```mermaid
erDiagram
    ClipJob ||--o{ FrameTrack : contains
    FrameTrack }o--|| PhaseSegment : grouped_into
    PhaseSegment }|--|| AnalysisReport : summarized_by

    ClipJob {
        string clip_id PK
        float duration_s
        int fps
        string court_pts_px
    }
    FrameTrack {
        string clip_id FK
        float timestamp_s
        string ball_xy_ft
        string players_xy_ft
    }
    PhaseSegment {
        string clip_id FK
        string phase "setup | attack | finish"
        float start_s
        float end_s
        string attacker_id
        string defender_id
    }
    AnalysisReport {
        string clip_id FK
        string attacker_text
        string defender_text
        string court_text
    }
```
