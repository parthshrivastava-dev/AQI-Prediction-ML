from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

# Load model and imputer
model = joblib.load("model/aqi_model.pkl")
imputer = joblib.load("model/imputer.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    values = [
        float(request.form["PM25"]),
        float(request.form["PM10"]),
        float(request.form["NO"]),
        float(request.form["NO2"]),
        float(request.form["NOx"]),
        float(request.form["NH3"]),
        float(request.form["CO"]),
        float(request.form["SO2"]),
        float(request.form["O3"]),
        float(request.form["Benzene"]),
        float(request.form["Toluene"]),
        float(request.form["Xylene"])
    ]

    data = imputer.transform([values])
    prediction = model.predict(data)[0]

    # AQI Category
    if prediction <= 50:
        category = "🟢 Good"
    elif prediction <= 100:
        category = "🟡 Satisfactory"
    elif prediction <= 200:
        category = "🟠 Moderate"
    elif prediction <= 300:
        category = "🔴 Poor"
    elif prediction <= 400:
        category = "🟣 Very Poor"
    else:
        category = "⚫ Severe"

    return render_template(
        "index.html",
        prediction_text=f"Predicted AQI: {prediction:.2f}",
        category_text=f"Category: {category}"
    )


if __name__ == "__main__":
    app.run(debug=True)