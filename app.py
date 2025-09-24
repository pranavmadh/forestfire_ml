from flask import Flask, render_template, request, jsonify
import pickle
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

application = Flask(__name__, template_folder="template")
app = application

ridge_model = pickle.load(open('model/ridge.pkl', 'rb'))
standard_scaler = pickle.load(open('model/scaler.pkl', 'rb'))

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/predictdata", methods=['GET', 'POST'])
def predict_datapoint():
    if request.method == "POST":
        Temperature = float(request.form.get('Temperature'))
        RH = float(request.form.get('RH'))
        Ws = float(request.form.get('Ws'))
        Rain = float(request.form.get('Rain'))
        FFMC = float(request.form.get('FFMC'))
        DMC = float(request.form.get('DMC'))
        ISI = float(request.form.get('ISI'))
        Classes = request.form.get('Classes')
        Region = request.form.get('Region')
       
        new_data = [[Temperature, RH, Ws, Rain, FFMC, DMC, ISI, Classes, Region]]
        
        scaled_data = standard_scaler.transform(new_data)

        prediction = ridge_model.predict(scaled_data)
        
        prediction_text = f"The predicted FWI (Fire Weather Index) is: {prediction[0]:.2f}"
        
        return render_template("home.html", prediction_text=prediction_text)
    else:
        return render_template("home.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)