# 🌐 AtmoGraph: Supply Chain Ripple Effect Predictor

**An AI-powered system for analyzing supply chain disruptions, extracting entity relationships, and predicting recovery time.**

## 📌 Project Overview

AtmoGraph is an Artificial Intelligence and Machine Learning-based project designed to analyze supply chain disruptions and understand their potential ripple effects across connected businesses, industries, and geographical regions.

A disruption in one location, such as a port strike or supplier failure, can affect multiple businesses and delay production and deliveries.

AtmoGraph combines Data Analytics, Natural Language Processing (NLP), Knowledge Graphs, and Machine Learning to extract meaningful insights from supply chain datasets and news articles.

The system also uses Machine Learning models to predict the recovery duration after a supply chain disruption.

## 🎯 Objectives

- Analyze supply chain disruption data.
- Identify important patterns and trends using Exploratory Data Analysis.
- Extract named entities from supply chain news using NLP.
- Identify relationships between companies, locations, and other entities.
- Build a knowledge graph to represent entity relationships.
- Predict supply chain recovery duration using Machine Learning.
- Generate useful insights for supply chain risk analysis.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib & Seaborn | Data visualization |
| spaCy | NLP and entity extraction |
| Scikit-learn | Machine Learning |
| Random Forest | Recovery time prediction |
| NetworkX | Knowledge graph construction |
| Neo4j | Planned graph database integration |
| Git & GitHub | Version control |

## 🔄 Project Workflow

AtmoGraph follows these major processing stages:

### 1. Data Collection
- Supply Chain Disruption Dataset
- Supply Chain News Articles

### 2. Data Preprocessing
- Data cleaning
- Missing value analysis
- Duplicate removal
- Data validation

### 3. Exploratory Data Analysis (EDA)
- Statistical analysis
- Data visualization
- Disruption pattern analysis
- Recovery duration analysis

### 4. NLP Processing
- Text processing using spaCy
- Named Entity Recognition (NER)
- Entity extraction from news articles

### 5. Relationship Extraction
- Identification of relationships between extracted entities.
- Generation of source, relationship, and target records.

### 6. Knowledge Graph
- Creation of entity nodes and relationships.
- Graph visualization using NetworkX.
- Graph export in PNG and GraphML formats.
- Neo4j database integration is a planned extension.

### 7. Feature Engineering
- Data transformation
- Categorical encoding
- Feature selection
- Preparation of training features.

### 8. Machine Learning
- Random Forest Regression
- Model training and evaluation
- Recovery duration prediction

### 9. Final Output
- Supply chain risk insights
- Extracted entity relationships
- Knowledge graph visualization
- Predicted recovery duration

## 📊 Dataset Description

The project uses a Supply Chain Disruption and Recovery Dataset.

**Dataset Information:**
- Total Records: 100,000
- Total Columns: 15
- Missing Values: 0
- Duplicate Records: 0

Important dataset attributes include:

- Disruption Type
- Industry
- Supplier Tier
- Supplier Region
- Supplier Size
- Disruption Severity
- Production Impact
- Revenue Loss
- Response Time
- Partial Recovery Days
- Full Recovery Days

## 🧠 Machine Learning Model

AtmoGraph uses Random Forest Regression to estimate the time required for supply chain recovery.

Two recovery prediction models have been developed:

| Model | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| Recovery Prediction | 31.92 | 45.24 | 0.3692 |
| Early Recovery Prediction | 31.79 | 45.10 | 0.3732 |

**Evaluation Metrics:**
- MAE: Mean Absolute Error
- RMSE: Root Mean Squared Error
- R²: Coefficient of Determination

The models estimate recovery duration in days.

## 🔍 NLP and Knowledge Graph

The NLP module uses spaCy to identify named entities from supply chain news.

The extracted entities are used to identify relationships between companies and geographical locations.

Example:

```text
BMW → ASSOCIATED_WITH → Germany
BMW → ASSOCIATED_WITH → China
```

The extracted entities and relationships are stored in CSV files and used to construct a knowledge graph.

The graph is currently generated using NetworkX and exported as PNG and GraphML files.

Neo4j integration is included as a further development step.

supply chain data and news into meaningful insights that can support better risk awareness and recovery planning.
