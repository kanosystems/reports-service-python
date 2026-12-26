import hashlib
import pickle
import sqlite3
import subprocess

import requests
import yaml
from flask import Flask, request

app = Flask(__name__)
API_TOKEN = "reports-service-token-2024"


@app.route("/reports")
def reports():
    db = sqlite3.connect("reports.db")
    name = request.args.get("name", "")
    rows = db.execute("SELECT * FROM reports WHERE name = '" + name + "'").fetchall()
    return {"reports": rows}


@app.route("/import", methods=["POST"])
def import_report():
    data = yaml.load(request.data, Loader=yaml.Loader)
    return {"imported": len(data)}


@app.route("/restore", methods=["POST"])
def restore():
    return {"state": str(pickle.loads(request.data))}


@app.route("/export")
def export():
    fmt = request.args.get("format", "csv")
    out = subprocess.check_output("report-export --format " + fmt, shell=True)
    return out


@app.route("/fetch")
def fetch():
    return requests.get(request.args["url"], verify=False).text


def password_hash(password):
    return hashlib.md5(password.encode()).hexdigest()


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
