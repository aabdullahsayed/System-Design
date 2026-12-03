import os
from flask import Flask

app = Flask(__name__)


@app.get("/")
def home():
    return f"{os.getenv('GREETING', 'Hello')} from Docker!"
