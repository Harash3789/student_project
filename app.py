from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

# Load trained Random Forest model
model = joblib.load("student_model.lb")

# To store previous predictions
history = []

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/about')
def about():
    return render_template("about.html")

@app.route('/history')
def show_history():
    return render_template("history.html", history=history)

@app.route('/project', methods=['GET','POST'])
def project():
    prediction = None
    if request.method == 'POST':
        # Get form data
        Hours_Studied = float(request.form['Hours_Studied'])
        Attendance = float(request.form['Attendance'])
        Extracurricular = request.form['Extracurricular']
        Parental_Involvement = request.form['Parental_Involvement']
        Study_Materials = request.form['Study_Materials']
        Tutoring = request.form['Tutoring']
        Health_Status = float(request.form['Health_Status'])

        print('output>>>>>>',Hours_Studied,Attendance,Extracurricular,Parental_Involvement,Study_Materials,Tutoring,Health_Status)

        input_data = [[Hours_Studied,Attendance,Extracurricular,Parental_Involvement,Study_Materials,Tutoring,Health_Status]]

        prediction = model.predict(input_data)[0]

        history.append((Hours_Studied,Attendance,Extracurricular,Parental_Involvement,Study_Materials,Tutoring,Health_Status, prediction))

        prediction = model.predict(input_data)[0]
        print("Prediction from model:", prediction)
        if prediction>=10:
            result= 'pass'
        else:
            result= 'fail'
        print(result)
        return render_template('project.html', prediction=prediction, status = result)
    return render_template("project.html", prediction=prediction)

if __name__ == '__main__':
    app.run(debug=True)
