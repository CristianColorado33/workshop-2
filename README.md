# 🎵 ETL Music Pipeline - Data Engineering Project

## 📌 Project Overview

This project implements a complete **ETL (Extract, Transform, Load) pipeline** using Apache Airflow to integrate and process music-related datasets (Spotify and Grammy Awards). The goal is to build a **dimensional data model** that enables efficient analytical queries and KPI generation.

---

## 🧱 Architecture

The pipeline follows a classic ETL architecture:

```text
Extract → Transform → Load → KPIs
```

### 🔹 Technologies Used

* Python
* Apache Airflow
* Pandas
* PostgreSQL (Data Warehouse)
* Docker

---

## 📂 Project Structure

```text
etl-workshop2/
│
├── dags/
│   └── etl_pipeline.py
│
├── scripts/
│   ├── extract/
│   │   ├── extract_spotify.py
│   │   └── extract_grammys.py
│   │
│   ├── transform/
│   │   └── run_transform.py
│   │
│   ├── load/
│   │   ├── load_to_csv.py
│   │   └── load_to_dw.py
│   │
│   └── kpis/
│       └── kpis.py
│
├── data/
│   ├── raw/
│   └── processed/
│
└── docker-compose.yml
```

---

## ⚙️ ETL Pipeline Description

### 1. 🟢 Extract

Data is extracted from raw CSV files:

* `spotify_dataset.csv`
* `the_grammy_awards.csv`

Functions:

* `extract_spotify(path)`
* `extract_grammys(path)`

These functions load the datasets into Pandas DataFrames.

---

### 2. 🟡 Transform

Data transformation includes:

* Data cleaning (removing nulls and duplicates)
* Column selection and normalization
* Data type adjustments
* Merging Spotify and Grammy datasets
* Feature preparation for analytics

Output:

* `final_dataset.csv`

---

### 3. 🔵 Load

#### 📁 Load to CSV

The transformed dataset is split into a **dimensional model**:

* `fact_music.csv`
* `dim_artist.csv`
* `dim_track.csv`
* `dim_year.csv`

#### 🗄️ Load to Data Warehouse

The dimensional tables are loaded into PostgreSQL:

* `fact_music` (fact table)
* `dim_artist`
* `dim_track`
* `dim_year`

---

## ⭐ Dimensional Model

A **Star Schema** is implemented for analytical efficiency:


           dim_artist
                |
dim_year — fact_music — dim_track
```

---

### 🔹 Fact Table: `fact_music`

Contains measurable metrics:

* popularity
* duration_ms
* danceability
* energy
* tempo

Foreign keys:

* artist_id
* track_id
* year_id

👉 This table represents the core analytical data.

---

### 🔹 Dimension Tables

#### 🎤 dim_artist

* artist_id
* artist

👉 Describes artists for grouping and aggregation.

---

#### 🎵 dim_track

* track_id
* track_name
* track_genre

👉 Provides song-level descriptive attributes.

---

#### 📅 dim_year

* year_id
* year

👉 Enables time-based analysis.

---

## 📊 KPIs (Key Performance Indicators)

The pipeline computes several KPIs:

* Total number of records
* Total unique songs
* Total unique artists
* Average popularity
* Top 5 most frequent artists

These KPIs are executed within Airflow and displayed in task logs.

---

## 🔄 Workflow Orchestration with Airflow

The DAG `etl_music_pipeline` defines the pipeline:

```text
extract → transform → load_csv → load_dw → kpis
```

Each step is implemented using `PythonOperator`.

---

## ▶️ How to Run the Project

### 1. Start Docker containers

```bash
docker-compose up -d
```

### 2. Access Airflow UI

```text
http://localhost:8080
```

### 3. Run the DAG

* Enable `etl_music_pipeline`
* Trigger manually

---

## 📁 Output Data

Processed files are stored in:

```text
/data/processed/
```

Generated files:

* final_dataset.csv
* fact_music.csv
* dim_artist.csv
* dim_track.csv
* dim_year.csv

---

## 🧠 Key Concepts Applied

* ETL Pipeline Design
* Data Cleaning and Transformation
* Dimensional Modeling (Star Schema)
* Data Warehousing
* Workflow Orchestration
* KPI Generation

---

## 🚀 Conclusion

This project demonstrates a complete data engineering workflow:

* Multi-source data integration
* Data transformation and normalization
* Dimensional modeling for analytics
* Loading into a Data Warehouse
* Automated orchestration with Airflow
* KPI generation for business insights

---

## Cristian Alexis Colorado Muñoz 

Developed as part of a Data Engineering practice project.
