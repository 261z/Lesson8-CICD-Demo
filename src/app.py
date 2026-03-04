from flask import Flask, request, render_template
from model import Model

app = Flask(__name__)


# Method 1: Via HTML Form
@app.route('/', methods=['GET', 'POST']) # Ensure that 'POST' has been added to methods
def home():
    if request.method == 'POST':
        form_input = dict(request.form)

        # Modified code
        age = int(form_input['age'])
        sex = form_input['sex']
        bmi = float(form_input['bmi'])
        children = int(form_input['children'])
        smoker = form_input['smoker']
        region = form_input['region']

        model_inputs = [age, sex, bmi, children, smoker, region]
        prediction = Model().predict(model_inputs)
        return render_template('index.html', prediction=prediction)

    return render_template('index.html')


# Method 2: Via POST API
@app.route('/api/predict', methods=['POST'])
def predict():
    request_data = request.get_json()

    # Added code in orange
    age = int(request_data['age'])
    sex = request_data['sex']
    bmi = float(request_data['bmi'])
    children = int(request_data['children'])
    smoker = request_data['smoker']
    region = request_data['region']

    model_inputs = [age, sex, bmi, children, smoker, region]
    prediction = Model().predict(model_inputs)

    return {'prediction': prediction}, 200


if __name__ == '__main__':
    app.run(debug=True)
