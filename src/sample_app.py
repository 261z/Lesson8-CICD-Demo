# src/sample_app.py

from flask import Flask, render_template, send_file

app = Flask(__name__)

# 1: Response with Text
@app.route('/')  # default method=['GET']
def home_page():
    return 'Welcome to the home page!'

# 2: Response with HTML template
@app.route('/html')
def get_html():
    return render_template('index.html')

# 3: Response with JSON
@app.route('/json')
def get_json():
    return {'success': True}

# 4: Response with File (Bonus)
@app.route('/file')
def get_file():
    file_path = '../model/catboost_model.pkl'
    return send_file(file_path, download_name='your_model_file.pkl',
                     as_attachment=True)


if __name__ == '__main__':
    app.run(debug=True)