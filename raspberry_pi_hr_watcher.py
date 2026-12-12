from datetime import datetime
import json
from flask import Flask, request, jsonify
from constants import (
    HEART_TRACKER_LOG,
    DATA_FOLDER,
    DATE_FORMAT,
    TIME_FORMAT
)

# TO RUN ON PI: python3 raspberry_pi_hr_watcher.py

# KILLING THE SCRIPT IF PORT IS STILL IN USE:
    # pgrep -af raspberry_pi_hr_watcher.py
    # kill -9 PORT_ID

app = Flask(__name__)

@app.route("/hr", methods=["POST"])
def receive_hr():
    data = request.get_json(silent=True) or {}
    bpm = data.get("bpm")
    right_now = datetime.now()
    current_time = right_now.strftime(TIME_FORMAT)
    current_date = right_now.strftime(DATE_FORMAT)
    
    with open(f"{DATA_FOLDER}/{HEART_TRACKER_LOG}", "a", encoding='utf-8') as f:
        f.write(
            json.dumps(
                {
                    "date": current_date,
                    "time": current_time,
                    "bpm": bpm
                }
            ) + "\n"
        )
        f.flush()
    return jsonify({"status": "ok", "bpm": bpm}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)