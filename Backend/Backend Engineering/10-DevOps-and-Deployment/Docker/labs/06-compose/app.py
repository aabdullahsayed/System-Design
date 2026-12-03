import os
from flask import Flask
from redis import Redis

app = Flask(__name__)
db = Redis(host=os.getenv("REDIS_HOST", "redis"), port=6379)


@app.get("/")
def home():
    return f"Visits: {db.incr('hits')}\n"
