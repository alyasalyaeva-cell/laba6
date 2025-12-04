from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return "Lab 6 - Variant 3: Tasks 3, 5, 9"

@app.route('/static-page')
def static_page():
    return render_template('static_page.html')

@app.route('/bootstrap')
def bootstrap_page():
    return render_template('bootstrap_page.html')

@app.route('/jinja-data')
def jinja_data():
    users = [{"name": "Test", "email": "test@example.com"}]
    return render_template('jinja_data.html', users=users)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
