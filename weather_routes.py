print("Weather Routes Loaded")

from flask import jsonify

from app import app


@app.route('/')

def home():
    return "HOME WORKING"


@app.route('/test')

def test():
    return "TEST WORKING"