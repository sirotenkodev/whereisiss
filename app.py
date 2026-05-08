from flask import Flask, render_template, request
import requests
from threading import Timer


app = Flask(__name__)

@app.route("/")
def index():
    pos = iss_position()
    return render_template(
        "index.html",
        latitude=pos["latitude"],
        longitude=pos["longitude"])

@app.route("/api/v1/coordinates")
def update_coordinates():
    pos = iss_position()
    return pos

def iss_position():
    return requests.get("https://api.wheretheiss.at/v1/satellites/25544").json()


if __name__ == "__main__":
    app.run("0.0.0.0", port=5000, debug=False)