from flask import Flask, render_template, request
import numpy as np
import pickle
import sklearn 

app=Flask(__name__)
sc=pickle.load(open('sc.pkl', 'rb'))
model=pickle.load(open('model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('homepage.html')

@app.route('/predict', methods=['POST'])
def predict():
    lst = []
    cp = int(request.form.get("chest pain type (4 values)", 0))  # Default to 0 if the field is missing
    if cp == 0:
        lst += [1,0,0,0]
    elif cp == 1:
        lst += [0,1,0,0]
    elif cp == 2:
        lst += [0,0,1,0]
    elif cp >= 3:
        lst += [0,0,0,1]
    trestbps = int(request.form["resting blood pressure"])
    lst += [trestbps]
    chol=int(request.form["serum cholestoral in mg/dl"])
    lst += [chol]
    fbs = int(request.form.get("fasting blood sugar > 120 mg/dl", 0))  # Default to 0 if missing
    if fbs == 0:
        lst += [1, 0]
    else:
        lst += [0, 1]
    restecg = int(request.form.get("resting electrocardiographic results (values 0,1,2)", 0))
    if restecg == 0:
        lst += [1,0,0]
    elif restecg == 1:
        lst += [0,1,0]
    else:
        lst += [0,0,1]
    thalach=int (request.form["maximum heart rate achieved"])
    lst += [thalach]
    exang = int(request.form.get("exercise induced angina", 0))
    if exang == 0:
        lst += [1, 0]
    else:
        lst += [0, 1]
    

    # Convert to NumPy array and make predictions
    final_features = np.array([lst])
    pred = model.predict(sc.transform(final_features))
    return render_template('result.html', prediction=pred)

if __name__ == "__main__":
    app.run(debug=True)

