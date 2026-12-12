from datetime import datetime
import json
from flask import Flask, request
from constants import (
    HEART_TRACKER_LOG,
    DATA_FOLDER,
    DATE_FORMAT,
    TIME_FORMAT
)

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

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)