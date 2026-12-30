from flask import Flask

app = Flask(__name__)


@app.get("/")
def home():
    return "Lost and found, coming soon"
