from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.get("/api/message")
def message():
    return jsonify({"message": "hello from local api", "module": "local-app"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
