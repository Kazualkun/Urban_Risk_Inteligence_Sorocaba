# 🌆 Urban Risk Intelligence – Sorocaba

## 📌 Overview

Urban Risk Intelligence is a data science and machine learning project designed to analyze and predict urban flooding risks using weather data.

This project was developed as a **study and experimentation initiative**, focusing on real-world problem solving using data pipelines, feature engineering, and predictive modeling.

The system collects weather data, processes it, and uses a machine learning model to estimate the **risk of flooding in Sorocaba (SP, Brazil)**.

---

## ⚠️ Disclaimer

Although the project is inspired by real-world studies and urban risk analysis concepts:

* The dataset used for training is **partially synthetic (fictitious)**
* Real-world data is still **limited and insufficient for scientific-grade conclusions**
* The model should **NOT be used for critical decision-making**

👉 This project is intended **for educational and experimental purposes only**

---

## 🎯 Objective

The main goal is to:

* Simulate a real-world urban risk prediction system
* Apply machine learning to environmental data
* Build a complete data pipeline (ingestion → processing → model → visualization)
* Demonstrate practical data science skills for portfolio usage

---

## 🧠 How It Works

### 1. Data Ingestion

* Weather data is collected using the Open-Meteo API
* Data includes:

  * Temperature
  * Humidity
  * Wind speed
  * Rain volume

Stored in:

```
data/raw/weather.csv
```

---

### 2. Feature Engineering

The system processes raw data and creates new features:

* Time features (hour, day)
* Accumulated rainfall (`rain_3h`)
* Heuristic flood risk label (`flood_risk`)

Output:

```
data/processed/data.csv
```

---

### 3. Model Training

A machine learning model is trained using:

* Features:

  * Rain
  * Humidity
  * Temperature
  * Rain accumulation (3h)
* Algorithm:

  * RandomForestClassifier

Output:

```
model.pkl
```

---

### 4. Prediction Dashboard

A simple dashboard built with Streamlit allows:

* Manual input of weather conditions
* Real-time flood risk prediction
* Visualization of model behavior

Run with:

```
streamlit run src/app/streamlit_app.py
```

---

## ⚙️ Technologies Used

* Python
* Pandas
* Scikit-learn
* Streamlit
* Requests
* Open-Meteo API

---

## 🚀 How to Run

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Collect data

```
python -m src.ingestion.weather_api
```

### 3. Process data

```
python -m src.processing.feature_engineering
```

### 4. Train model

```
python -m src.models.train
```

### 5. Run dashboard

```
streamlit run src/app/streamlit_app.py
```

---

## 📊 Model Limitations

* Dataset is small and partially synthetic
* Flood labels are based on heuristics (not real events)
* Model may present bias or unrealistic predictions
* Performance depends heavily on data quality

---

## 🌍 Adaptation to Other Cities

This project is configured for **Sorocaba (SP, Brazil)**.

To use it in another city:

* Change coordinates in `weather_api.py`
* Collect new data
* Retrain the model

---

## 📜 License & Usage

This project is **free to use, modify, and distribute**.

You are allowed to:

* Use it for learning
* Modify and improve the model
* Apply it to other cities

👉 **Author request (not mandatory, but appreciated):**

If you use this project:

* For commercial purposes
* Or without significant modifications

Please mention the original author as a courtesy.

---

## 👨‍💻 Author

Developed by **Kazuo Momma**

---

## 🚧 Project Status

⚠️ This project is still in development

Future improvements may include:

* Real flood event integration
* Better time-series modeling
* Improved data quality
* Advanced feature engineering
* Model evaluation metrics

---

## 💡 Final Note

This project demonstrates how real-world problems can be approached using data science — even with limited data.

It is not about perfection, but about **learning, experimentation, and continuous improvement**.
