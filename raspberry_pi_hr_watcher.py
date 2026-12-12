from datetime import datetime
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/hr", methods=["POST"])
def receive_hr():
    data = request.get_json(silent=True) or {}
    bpm = data.get("bpm")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] Heart Rate: {bpm} BPM", flush=True)
    return jsonify({"status": "ok", "bpm": bpm}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)