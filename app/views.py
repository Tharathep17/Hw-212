from app import app

@app.route('/')
def home():
    return "Tharathep says 'Hello World!'"

