from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

model = joblib.load("model.joblib")

feature_names = ['studytime', 'failures', 'absences', 'G1', 'G2']

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    if request.method == "POST":
        try:
            features = [float(request.form[feat]) for feat in feature_names]
            features_np = np.array(features).reshape(1, -1)
            pred = model.predict(features_np)[0]
            prediction = "Pass" if pred == 1 else "Fail"
        except Exception as e:
            prediction = f"Error: {e}"
    return render_template("index.html", features=feature_names, prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)
