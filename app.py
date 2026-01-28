import requests
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return requests.get("http://example.com").text
