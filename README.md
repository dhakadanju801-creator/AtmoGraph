# AtmoGraph
┌──────────────────────────────────────────────────────────────┐
│                         ATMOGRAPH                             │
│       Supply Chain Ripple Effect Predictor                   │
└──────────────────────────────┬───────────────────────────────┘
                               │
                ┌──────────────▼──────────────┐
                │       DATA COLLECTION       │
                │                            │
                │  Supply Chain Dataset      │
                │  Supply Chain News         │
                └──────────────┬─────────────┘
                               │
                ┌──────────────▼─────────────┐
                │       DATA PREPROCESSING   │
                │                            │
                │  Data Cleaning             │
                │  Missing Value Analysis    │
                │  Duplicate Removal         │
                └──────────────┬─────────────┘
                               │
                ┌──────────────▼─────────────┐
                │   EXPLORATORY DATA ANALYSIS│
                │                            │
                │  Statistical Analysis      │
                │  Data Visualization        │
                │  Disruption Analysis       │
                └──────────────┬─────────────┘
                               │
                 ┌─────────────┴──────────────┐
                 │                            │
       ┌─────────▼──────────┐      ┌──────────▼─────────┐
       │   NLP PROCESSING   │      │ FEATURE ENGINEERING│
       │                    │      │                    │
       │  spaCy             │      │  Data Transformation│
       │  Entity Extraction │      │  Feature Selection │
       └─────────┬──────────┘      └──────────┬─────────┘
                 │                            │
       ┌─────────▼──────────┐      ┌──────────▼─────────┐
       │ RELATIONSHIP       │      │  MACHINE LEARNING │
       │ EXTRACTION         │      │                   │
       │                    │      │ Random Forest     │
       │ Entity Relations   │      │ Regression        │
       └─────────┬──────────┘      └──────────┬─────────┘
                 │                            │
       ┌─────────▼──────────┐      ┌──────────▼─────────┐
       │  KNOWLEDGE GRAPH   │      │ RECOVERY PREDICTION│
       │                    │      │                    │
       │  Neo4j (Planned)   │      │ Recovery Duration │
       │  Graph Analysis    │      │ Prediction        │
       └─────────┬──────────┘      └──────────┬─────────┘
                 │                            │
                 └─────────────┬──────────────┘
                               │
                ┌──────────────▼─────────────┐
                │       FINAL OUTPUT         │
                │                            │
                │  Supply Chain Risk Insights│
                │  Entity Relationships      │
                │  Recovery Time Prediction  │
                └────────────────────────────┘
