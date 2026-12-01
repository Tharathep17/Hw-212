from flask import jsonify
from app import app
from app import hw_views

@app.route('/')
def home():
    return "Tharathep says 'Hello World!'"

@app.route('/phonebook')
def index():
    return app.send_static_file('phonebook.html')

@app.route("/api/data")
def data():
    d = {
        "Alice": "(708) 727-2377", 
        "Tharathep": "06-3745-2767"
    }
    return jsonify(d)

@app.route('/lab02')
def resume():
    return app.send_static_file('lab02_resume.html')
