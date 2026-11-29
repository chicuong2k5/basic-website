from flask import Flask, send_from_directory
import os

app = Flask(__name__, static_folder=None)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@app.route("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")

@app.route("/<path:filename>")
def serve_file(filename):
    return send_from_directory(BASE_DIR, filename)
