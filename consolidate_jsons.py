from datetime import datetime
import json

from constants import (
    FILE_DIFF_LOG,
    EYE_TRACKER_LOG,
    HEART_TRACKER_LOG,
    DATA_FOLDER,
    DATE_FORMAT,
    TIME_FORMAT,
)

FILE_DIFF_PATH = f"{DATA_FOLDER}/{FILE_DIFF_LOG}"
EYE_TRACKER_PATH = f"{DATA_FOLDER}/{EYE_TRACKER_LOG}"
HEART_TRACKER_PATH = f"{DATA_FOLDER}/{HEART_TRACKER_LOG}"

def load_json(path):
    
    output_list = []
    
    with open(path, "r",encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                output_list.append(json.loads(line))
            except:
                continue
    return output_list
            

def main():
    file_diff_data = load_json(FILE_DIFF_PATH)
    eye_tracker_data = load_json(EYE_TRACKER_PATH)
    heart_tracker_data = load_json(HEART_TRACKER_PATH)

    print(file_diff_data)
    
if __name__ == "__main__":
    main()