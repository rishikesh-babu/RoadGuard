# RoadGuard

```text 
RoadGuard/
├── training/                      # Model training code
│   ├── road_defect/
│   │   ├── train.py
│   │   └── data.yaml
|
│   |── traffic/
│   |   ├── train.py
│   |   └── data.yaml
|
|   └── accident/
|       ├── train.py
|       └── data.yaml
|
├── models/                         # Trained model weights
│   ├── road_defect/
│   │   └── best.pt
|
│   └── traffic/
│       └── best.pt
│
├── ml_pipeline/                    # Computer vision modules
│   ├── road_defect/
│   │   ├── detect.py
│   │   ├── severity.py
│   │   └── quality_score.py
│   │
│   ├── traffic/
│   │   ├── detect_track.py
│   │   ├── speed_estimation.py
│   │   ├── density_flow.py
│   │   └── congestion.py
│   │
│   ├── accident/
│   │   ├── trajectory.py
│   │   ├── suspicious_movement.py
│   │   └── incident_detection.py
│   │
│   ├── gps/
│   │   ├── frame_location.py
│   │   └── map_matching.py
│   │
│   └── common/
│       ├── video_reader.py
│       └── result_export.py
│
├── backend/                        # Flask / FastAPI backend
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── api/
│   │   │   ├── videos.py
│   │   │   ├── roads.py
│   │   │   ├── defects.py
│   │   │   ├── traffic.py
│   │   │   └── incidents.py
│   │   ├── services/
│   │   │   ├── processing.py
│   │   │   └── gis_service.py
│   │   ├── schemas/
│   │   └── database/
│   │       ├── connection.py
│   │       └── models.py
│   └── requirements.txt
│
├── frontend/                       # React GIS dashboard
│   ├── public/
│   └── src/
│       ├── components/
│       │   ├── MapView.jsx
│       │   ├── MapLegend.jsx
│       │   ├── FilterPanel.jsx
│       │   ├── StatCard.jsx
│       │   └── EvidenceViewer.jsx
│       ├── pages/
│       │   ├── Dashboard.jsx
│       │   ├── RoadQuality.jsx
│       │   ├── TrafficAnalysis.jsx
│       │   ├── IncidentAnalysis.jsx
│       │   └── VideoProcessing.jsx
│       ├── services/
│       │   └── api.js
│       ├── hooks/
│       └── App.jsx
│
├── data/
│   ├── input_videos/
│   ├── sample_datasets/
│   └── processed/
│
├── storage/                        # Generated evidence
│   ├── defect_images/
│   ├── annotated_videos/
│   └── incident_clips/
│
├── database/
│   ├── schema.sql
│   └── seed_data.sql
│
├── tests/
├── .env.example
├── .gitignore
└── README.md
```