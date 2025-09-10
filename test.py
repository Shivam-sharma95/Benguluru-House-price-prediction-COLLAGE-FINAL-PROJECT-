from flask import Flask, render_template, request
import pandas as pd
import pickle
import numpy as np

app = Flask(__name__)

# Load data and model
data = pd.read_csv("cleaned_data.csv")
pipe = pickle.load(open("RidgeModel.pkl", "rb"))

@app.route('/')
def home():
    locations = sorted(data['location'].dropna().unique())
    return render_template('index.html', locations=locations)

@app.route('/predict', methods=['POST'])
def predict():
    location = request.form.get('location')
    bhk = request.form.get('bhk')
    bath = request.form.get('bath')
    sqft = request.form.get('total_sqft')

    # Input validation
    if not location or not bhk or not bath or not sqft:
        return "Please fill all input fields"

    try:
        bhk = int(bhk)
        bath = int(bath)
        sqft = float(sqft)
    except ValueError:
        return "Invalid numeric values"

    input_df = pd.DataFrame([[location, sqft, bath, bhk]],
                            columns=['location', 'total_sqft', 'bath', 'bhk'])

    # prediction = pipe.predict(input_df)[0] * 1e5
    prediction = abs(pipe.predict(input_df)[0] * 1e5)

    return str(np.round(prediction, 2))

if __name__ == '__main__':
    app.run(debug=True)
