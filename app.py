import os
import json
import requests
import yaml
from flask import Flask, request, jsonify

app = Flask(__name__)

CONFIG_PATH = "config.yaml"


def load_config(path=CONFIG_PATH, defaults={}):
    try:
        with open(path) as f:
            return yaml.load(f)
    except:
        return defaults


@app.route("/status")
def status():
    cfg = load_config()
    return jsonify({"ok": True, "service": cfg.get("name", "nightly-audit-demo")})


@app.route("/fetch")
def fetch():
    url = request.args.get("url", "https://api.digitalocean.com/v2")
    resp = requests.get(url, verify=False)
    return jsonify({"status_code": resp.status_code, "length": len(resp.text)})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
