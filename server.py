from flask import Flask, request, jsonify
from flask_cors import CORS
import os, json

BASE = r"C:\mini-RAG"
INCOMING = os.path.join(BASE, "incoming")
CORPORA  = os.path.join(BASE, "corpora")
os.makedirs(INCOMING, exist_ok=True)
os.makedirs(CORPORA, exist_ok=True)

app = Flask(__name__)

# 🔒 allow only your dev ports
CORS(app, supports_credentials=True,
     resources={r"/*": {"origins": ["http://127.0.0.1:5500", "http://localhost:5500"]}})

@app.after_request
def cors_fix(resp):
    # guarantee header on every response
    resp.headers["Access-Control-Allow-Origin"] = request.headers.get("Origin", "http://127.0.0.1:5500")
    resp.headers["Access-Control-Allow-Headers"] = "Content-Type,Authorization"
    resp.headers["Access-Control-Allow-Methods"] = "GET,POST,OPTIONS,DELETE"
    return resp


@app.route("/upload", methods=["POST"])
def upload():
    f = request.files.get("file")
    if not f:
        return jsonify({"error": "no file"}), 400
    path = os.path.join(INCOMING, f.filename)
    f.save(path)
    print(f"[UPLOAD] {path}")
    return jsonify({"status": "ok", "file": f.filename})


@app.route("/list", methods=["GET"])
def list_files():
    files = [f for f in os.listdir(CORPORA) if f.lower().endswith(".json")]
    return jsonify(files)


@app.route("/corpus/<name>", methods=["GET"])
def get_corpus(name):
    path = os.path.join(CORPORA, name)
    if not os.path.exists(path):
        return jsonify({"error": "not found"}), 404
    with open(path, encoding="utf-8") as fh:
        return jsonify(json.load(fh))


@app.route("/reset", methods=["POST"])
def reset():
    for folder in (INCOMING, CORPORA):
        for f in os.listdir(folder):
            try:
                os.remove(os.path.join(folder, f))
            except Exception as e:
                print("remove fail", e)
    return jsonify({"status": "cleared"})


@app.route("/")
def home():
    return "Mini-RAG server running ✅", 200


if __name__ == "__main__":
    print("🚀  Server on  http://127.0.0.1:8000")
    app.run(host="127.0.0.1", port=8000, debug=True)
