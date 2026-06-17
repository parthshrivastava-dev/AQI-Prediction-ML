# 🌍 Air Quality Index Prediction using Machine Learning

## 📌 Overview

This project predicts the **Air Quality Index (AQI)** using Machine Learning. A **Random Forest Regressor** is trained on a real-world air quality dataset and deployed as a web application using **Flask**. Users can enter pollutant values and instantly receive the predicted AQI along with its category.

---

## 🚀 Features

* Predict AQI from pollutant concentrations
* Machine Learning model using Random Forest Regressor
* Flask-based web application
* User-friendly HTML interface
* AQI category classification (Good, Satisfactory, Moderate, Poor, Very Poor, Severe)
* Missing value handling using SimpleImputer

---

## 🛠 Tech Stack

* Python
* Pandas
* NumPy
* Scikit-learn
* Flask
* HTML/CSS
* Joblib

---

## 📂 Project Structure

```
AQI-Prediction/
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
├── dataset/
├── model/
├── templates/
├── static/
└── screenshots/
```

---

## 📊 Dataset

The project uses a real-world Air Quality dataset containing pollutant values such as:

* PM2.5
* PM10
* NO
* NO₂
* NOx
* NH₃
* CO
* SO₂
* O₃
* Benzene
* Toluene
* Xylene

Target Variable:

* AQI (Air Quality Index)

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/AQI-Prediction-ML.git
```

Move into the project folder:

```bash
cd AQI-Prediction-ML
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open your browser:

```
http://127.0.0.1:5000
```

---

## 📈 Machine Learning Model

Algorithm Used:

* Random Forest Regressor

Performance:

* R² Score ≈ **0.91**
* Mean Absolute Error ≈ **20.6**

---

## 📸 Screenshots

* Home Page
* Prediction Page
* AQI Category Output

(Add screenshots inside the screenshots folder.)

---

## 🔮 Future Improvements

* Live AQI API integration
* Weather data integration
* Interactive charts and analytics
* User authentication
* Cloud deployment (Render/AWS)

---

## 👨‍💻 Author

**Parth Shrivastava**

B.Tech CSE Student

Jaypee University of Engineering and Technology, Guna
