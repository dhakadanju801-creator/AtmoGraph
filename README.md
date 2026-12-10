# 🌐 AtmoGraph: Supply Chain Ripple Effect Predictor

**An AI-powered system for analyzing supply chain disruptions, extracting entity relationships, constructing knowledge graphs, and predicting recovery time using Machine Learning.**

---

## 📌 Project Overview

AtmoGraph is an Artificial Intelligence and Machine Learning-based project designed to analyze supply chain disruptions and understand their potential ripple effects across connected businesses, industries, suppliers, and geographical regions.

A disruption in one location, such as a port strike, natural disaster, or supplier failure, can affect multiple businesses, interrupt production, and delay product deliveries across the supply chain.

AtmoGraph combines Data Analytics, Natural Language Processing (NLP), Knowledge Graphs, and Machine Learning to transform supply chain data and news information into meaningful insights.

The system extracts entities and relationships from supply chain news, constructs a knowledge graph, and uses Machine Learning models to estimate supply chain recovery duration.

**Project Goal:** To improve supply chain risk awareness by identifying disruption patterns, understanding entity relationships, and estimating recovery time.

---

## 🎯 Project Objectives

- Analyze supply chain disruption and recovery data.
- Identify important patterns and trends using Exploratory Data Analysis (EDA).
- Extract named entities from supply chain news using NLP.
- Identify relationships between companies, locations, and other entities.
- Construct and visualize a knowledge graph.
- Predict supply chain recovery duration using Machine Learning.
- Generate useful insights for supply chain risk analysis.
- Explore graph-based approaches for understanding disruption propagation.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and preprocessing |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| spaCy | NLP and Named Entity Recognition |
| Scikit-learn | Machine Learning |
| Random Forest | Recovery time prediction |
| NetworkX | Knowledge graph construction |
| PyTorch Geometric | Planned graph-based learning |
| Neo4j | Planned graph database integration |
| Git & GitHub | Version control |

---

## 🔄 Project Workflow

AtmoGraph follows an end-to-end processing pipeline consisting of the following stages:

### 1. Data Collection

- Supply Chain Disruption and Recovery Dataset.
- Supply chain news articles.

### 2. Data Preprocessing

- Data cleaning and validation.
- Missing value analysis.
- Duplicate record removal.
- Data transformation.

### 3. Exploratory Data Analysis (EDA)

- Statistical analysis.
- Data visualization.
- Disruption pattern analysis.
- Recovery duration analysis.
- Identification of important dataset features.

### 4. NLP Processing

- Text processing using spaCy.
- Named Entity Recognition (NER).
- Extraction of organizations, geographical locations, and other entities.
- Generation of structured entity information.

### 5. Relationship Extraction

- Identification of relationships between extracted entities.
- Processing of entity connections.
- Generation of structured source, relationship, and target records.
- Storage of extracted relationships in CSV format.

### 6. Knowledge Graph Construction

- Creation of entity nodes.
- Representation of relationships as graph edges.
- Graph construction using NetworkX.
- Graph visualization and export.

**Generated Outputs:**
- `atmograph_knowledge_graph.png`
- `atmograph_knowledge_graph.graphml`

### 7. Feature Engineering

- Selection of relevant input features.
- Categorical and numerical feature preparation.
- Preparation of training features and target variables.
- Data validation before model training.

### 8. Machine Learning

- Random Forest Regression.
- Recovery-time prediction.
- Model evaluation using MAE, RMSE, and R².
- Comparison of recovery prediction models.

### 9. Final Output

- Supply chain disruption insights.
- Extracted entities and relationships.
- Knowledge graph visualization.
- Predicted recovery duration in days.

---

## 📊 Dataset Description

AtmoGraph uses a Supply Chain Disruption and Recovery Dataset.

### Dataset Information

| Attribute | Details |
|---|---|
| Total Records | 100,000 |
| Total Columns | 15 |
| Missing Values | 0 |
| Duplicate Records | 0 |

### Important Dataset Features

- Disruption ID
- Disruption Type
- Industry
- Supplier Tier
- Supplier Region
- Supplier Size
- Backup Supplier Availability
- Disruption Severity
- Production Impact Percentage
- Revenue Loss
- Response Type
- Response Time
- Partial Recovery Days
- Full Recovery Days
- Permanent Supplier Change

**Prediction Target:** `full_recovery_days`

The dataset is used to analyze disruption characteristics and train Machine Learning models for recovery-time estimation.

---

## 🧠 Machine Learning Models

AtmoGraph uses Random Forest Regression to estimate the time required for supply chain recovery after a disruption.

Two recovery prediction models have been developed and evaluated.

### Model Performance

| Model | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| Recovery Prediction | 31.92 | 45.24 | 0.3692 |
| Early Recovery Prediction | 31.79 | 45.10 | 0.3732 |

### Evaluation Metrics

- **MAE (Mean Absolute Error):** Measures the average absolute difference between actual and predicted recovery days.
- **RMSE (Root Mean Squared Error):** Measures prediction error while giving greater weight to larger errors.
- **R² Score:** Measures how much variation in the target variable is explained by the model.

Both models estimate recovery duration in days.

---

## 🔍 NLP and Knowledge Graph

The NLP module uses spaCy to process supply chain news and identify named entities.

The extracted information is used to identify relationships between organizations and geographical locations.

### Example Entity Relationships

```text
BMW → ASSOCIATED_WITH → Germany
Germany → LOCATION_ENTITY → Supply Chain
China → LOCATION_ENTITY → Supply Chain
```

The extracted entities and relationships are stored in structured CSV files.

NetworkX is used to construct the knowledge graph, which is exported into PNG and GraphML formats.

Neo4j integration is considered a future extension for database-backed graph storage and querying.

