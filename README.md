# MES-Production-Tracking-OEE-Dashboard-
REST API and dashboard for manufacturing production tracking and OEE calculation built with FastAPI, SQLite and Streamlit.

## 📌 Overview

This project is a lightweight Manufacturing Execution System (MES) prototype designed to simulate production tracking and Overall Equipment Effectiveness (OEE) monitoring in a factory environment.

It combines a REST API backend with an interactive dashboard to provide visibility into machine performance, downtime, and production quality.

---

## 🎯 Objectives

* Track machine status (Running, Idle, Fault)
* Capture production data (good parts, rejects, runtime, downtime)
* Compute OEE (Availability × Performance × Quality)
* Visualize performance using a dashboard

---

## 🛠 Tech Stack

* Python
* FastAPI (REST API backend)
* SQLite (database)
* Streamlit (dashboard)
* Pandas (data processing)

---

## 🏗 System Architecture

* Backend API handles data storage and OEE calculation
* SQLite database stores production and machine data
* Streamlit dashboard visualizes metrics and trends

---

## ⚙️ How to Run

### 1. Clone the repository

git clone https://github.com/crypticc/MES-Production-Tracking-OEE-Dashboard.git
cd MES-Production-Tracking-OEE-Dashboard

### 2. Create virtual environment

python -m venv venv
venv\Scripts\activate

### 3. Install dependencies

pip install -r requirements.txt

### 4. Run backend

uvicorn backend.main:app --reload

### 5. Run dashboard

python -m streamlit run dashboard/app.py

---

## 📊 Features

* REST API for production and machine data
* Real-time OEE calculation
* Interactive dashboard with charts
* Simulated production data generation

---

## 🧪 Example Workflow

1. Create a machine via API
2. Add production data
3. View OEE metrics
4. Visualize trends in dashboard

---

## 📈 OEE Explanation

OEE (Overall Equipment Effectiveness) is calculated as:

OEE = Availability × Performance × Quality

* Availability → runtime vs downtime
* Performance → production rate
* Quality → good vs defective products

---

## 🚀 Future Improvements

* Real-time streaming data (IoT integration)
* Machine fault classification
* User authentication
* Cloud deployment (AWS/Azure)

---

## 🧠 Key Insight

While OEE calculation itself is straightforward, the system enables aggregation and visualization of production data across machines, helping identify inefficiencies and support data-driven decision-making in manufacturing.

---

## 👤 Author

Achyut Luitel

---

## Output

![Image 1](im1.png)
![Image 2](im2.png)
![Image 3](im3.png)
![Image 4](im4.png)
![Image 4](im5.png)
![Image 4](im6.png)
![Image 4](im7.png)
![Image 4](im8.png)
![Image 4](im9.png)

---
