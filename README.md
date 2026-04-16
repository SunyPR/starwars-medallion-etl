# 🌌 Star Wars ETL Pipeline — Medallion Architecture

An end-to-end ETL (Extract, Transform, Load) pipeline that fetches data from the **SWAPI (Star Wars API)**, processes character information, and stores it in **MongoDB** following the **Medallion Architecture** pattern.

---

## 🏗️ Architecture: Medallion Pattern

This project implements two layers of data maturity:

### 🥉 Bronze Layer (Raw)
- Ingests raw JSON data directly from the API  
- Data is stored **as-is** to ensure a single source of truth  

### 🥇 Gold Layer (Transformed)
Cleaned and enriched data with the following transformations:

- **Data Cleaning**
  - Standardizing names (Title Case)
  - Converting string values to integers (height, mass)

- **Feature Engineering**
  - Calculating **BMI (Body Mass Index)** for each character

- **Metadata**
  - Adding processing timestamps
  - Source tracking

---

## 🛠️ Tech Stack

- **Language:** Python 3.x  
- **Database:** MongoDB (NoSQL)  
- **Containerization:** Docker & Docker Compose  
- **Monitoring:** Mongo Express (Web UI for MongoDB)  
- **Libraries:** `requests`, `pymongo`  

---

## 📂 Project Structure

```
.
├── extract_starwars.py     # API wrapper to fetch character data
├── transform_starwars.py   # Data cleaning + BMI calculation
├── load_starwars.py        # Upsert logic for Bronze & Gold layers
├── main_starwars.py        # Pipeline entry point
└── docker-compose.yml      # MongoDB + Mongo Express services
```

---

## 🚀 How to Run

### 1. Launch containers

```bash
docker-compose up -d
```

### 2. Access database UI

Go to: http://localhost:8082  
- **User:** `suny`  
- **Password:** `suny123`  

### 3. Execute pipeline

```bash
python main_starwars.py
```

---

## 📌 Key Concepts Demonstrated

- Medallion Architecture (Bronze → Gold)
- ETL pipeline design
- NoSQL data modeling (MongoDB)
- Data cleaning and transformation
- Feature engineering (BMI calculation)
- Dockerized data workflows

---

## 💡 Notes

This project was built as a practical demonstration of:
- Data Engineering fundamentals  
- NoSQL-based pipelines  
- Structured data processing using Python  

---

<div align="center">

<i>May the data be with you ✨</i>

</div>
