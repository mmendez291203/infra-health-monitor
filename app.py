from flask import Flask, jsonify
from monitor import get_metrics

app = Flask(__name__)


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/metrics")
def metrics():
    return jsonify(get_metrics())


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
