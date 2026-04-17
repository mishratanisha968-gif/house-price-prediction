import pickle
import numpy as np
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# Load model and scaler
with open('models/house_price_model.pkl', 'rb') as f:
    model = pickle.load(f)

with open('models/scaler.pkl', 'rb') as f:
    scaler = pickle.load(f)

@app.route('/')
def home():
    return render_template('index.html')  # ← uses templates/index.html

@app.route('/predict', methods=['POST'])
def predict_api():
    data = request.get_json()
    features = [[
        data['MedInc'], data['HouseAge'], data['AveRooms'],
        data['AveBedrms'], data['Population'], data['AveOccup'],
        data['Latitude'], data['Longitude']
    ]]
    scaled = scaler.transform(features)
    prediction = model.predict(scaled)[0]
    return jsonify({'predicted_price_usd': round(prediction * 100000, 2)})

if __name__ == '__main__':
    app.run(debug=True)