<h1 align="center">
  MatRisk AI 🚀
</h1>

<p align="center">
  <strong>Predictive Material Intelligence for Financial Risk Modelling, Commodity Valuation & Infrastructure Asset Analytics</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-blue.svg" alt="Python Version">
  <img src="https://img.shields.io/badge/Streamlit-App-FF4B4B.svg" alt="Streamlit">
  <img src="https://img.shields.io/badge/Machine%20Learning-XGBoost%20%7C%20Random%20Forest-green.svg" alt="ML Models">
  <img src="https://img.shields.io/badge/Docker-Supported-2496ED.svg" alt="Docker">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License">
</p>

---

## 📖 Overview

**MatRisk AI** is an end-to-end, cross-domain AI platform designed to bridge the gap between **Material Science**, **Financial Analytics**, and **Infrastructure Failure Prediction**. 

By fusing physical material properties with volatile financial markets, MatRisk AI provides predictive insights into infrastructure asset degradation, commodity valuations, and compound risk scoring. It culminates in an interactive analytics dashboard and a gamified simulation environment (**MatRisk Lab**).

---

## 🌟 Key Features

1. **Material Property Intelligence:** Predictive regression (using XGBoost) for physical properties like Bulk Modulus, Shear Modulus, and Density.
2. **Infrastructure Failure Prediction:** Classification and survival analysis (using Random Forest) for infrastructure asset health, structural deficiencies, and condition ratings.
3. **Cross-Domain Feature Fusion:** Engineered datasets combining physical constraints with economic/commodity signals.
4. **Interactive Dashboard:** A full-stack Streamlit application featuring multi-page analytics and real-time data visualisations.
5. **MatRisk Lab:** A gamified simulation module allowing users to manage infrastructure portfolios against simulated commodity shocks and financial volatility.

---

## 🏗️ Architecture & Folder Structure

```text
MatRisk_AI/
│
├── data/                    # Datasets (Ignored in Version Control)
│   ├── raw/                 # Original CSV datasets
│   ├── processed/           # Cleaned and feature-engineered datasets
│   └── outputs/             # EDA visualisations and saved ML models (*.pkl)
│
├── notebooks/               # Jupyter notebooks & scripts for EDA
│   └── eda_script.py        # Automated Exploratory Data Analysis generator
│
├── src/                     # Core Python Source Code
│   ├── data_prep/           # Data loading, cleaning, and feature engineering
│   │   ├── main.py          # Data pipeline orchestrator
│   │   ├── load.py          
│   │   ├── clean.py         
│   │   └── features.py      
│   │
│   ├── models/              # Machine Learning pipelines
│   │   ├── train_material.py        # XGBoost regression pipeline
│   │   └── train_infrastructure.py  # Random Forest classification pipeline
│   │
│   └── dashboard/           # Streamlit Frontend application
│       └── app.py
│
├── .gitignore               # Git ignore rules
├── Dockerfile               # Containerization config for deployment
├── requirements.txt         # Project dependencies
└── README.md                # Project documentation
```

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/MatRisk-AI.git
cd MatRisk-AI
```

### 2. Environment Setup
Create a virtual environment and install dependencies:
```bash
python -m venv .venv
# Activate on Windows:
.\.venv\Scripts\Activate.ps1
# Activate on macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

### 3. Add Datasets
Place your datasets in the `data/raw/` directory. Required files:
- `DS1_material_properties_5500.csv`
- `DS2_commodity_prices_10yr.csv`
- `DS3_infrastructure_bridges_5000.csv`
- `DS4_crossdomain_features_daily.csv`
- `DS5_element_prices_monthly.csv`
- `DS6_historical_failures_2000.csv`

*(Note: Data files are ignored via `.gitignore` to maintain repo cleanliness and data privacy).*

---

## 🧠 Pipeline Execution

**Step 1: Data Engineering Pipeline**
Cleans the raw datasets and generates feature-engineered outputs.
```bash
python -m src.data_prep.main
```

**Step 2: Exploratory Data Analysis (EDA)**
Generates statistical analyses and visualisations (saved to `data/outputs/`).
```bash
python -m notebooks.eda_script
```

**Step 3: Train Machine Learning Models**
Trains the XGBoost and Random Forest models and saves the `.pkl` files.
```bash
python -m src.models.train_material
python -m src.models.train_infrastructure
```

---

## 📊 Running the Dashboard

Launch the Streamlit interactive dashboard locally:
```bash
streamlit run src/dashboard/app.py
```
Open your browser and navigate to `http://localhost:8501`.

---

## 🐳 Docker Deployment

To deploy the application seamlessly using Docker:

1. Build the Docker image:
```bash
docker build -t matrisk_ai .
```

2. Run the container:
```bash
docker run -p 8501:8501 matrisk_ai
```

---

## 📈 Future Roadmap
- **Advanced Graph Neural Networks (GNNs):** For modeling molecular structures.
- **Explainable AI (SHAP):** Deeper integration into the dashboard for model transparency.
- **Real-Time API:** FastAPI backend to serve model inference to external services.

---

## 🤝 Contributing
Contributions are welcome! Please fork the repository and submit a pull request with your enhancements.

## 📄 License
This project is licensed under the MIT License - see the LICENSE file for details.
