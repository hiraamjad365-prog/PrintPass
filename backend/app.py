import os
from dotenv import load_dotenv
from flask import Flask, jsonify
from flask_cors import CORS

load_dotenv()

app = Flask(__name__)
CORS(app)

app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret-change-me")
app.config["UPLOAD_FOLDER"] = os.getenv("UPLOAD_FOLDER", "backend/uploads")
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

@app.get("/api/health")
def health_check():
    return jsonify({"status": "ok", "service": "printpass-backend"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
