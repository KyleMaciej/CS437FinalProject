from datetime import datetime
import json

from constants import (
    FILE_DIFF_LOG,
    EYE_TRACKER_LOG,
    HEART_TRACKER_LOG,
    DATA_FOLDER,
    DATE_FORMAT,
    TIME_FORMAT,
    DATA_KEYS,
    TIME_KEY,
    DATE_KEY,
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


def parse_files(dict_list):
    
    updated_list = []
    for row in dict_list:
        temp_dict = {}
        for key in DATA_KEYS:
            value = row.get(key, None)
            if value is None:
                continue
            if value == "bpm":
                value_list = [int(word) for word in value.split(":") if word.isdigit()]
                if value_list:
                    temp_dict[key] = value_list[0]
            else:
                temp_dict[key] = value
        
        # WE WANT TO CREATE DATETIME OBJECTS SO IT'S EASY TO COMPARE
        temp_dict["datetime"] = datetime.strptime(f"{row["date"]} {row["time"]}", f"{DATE_FORMAT} {TIME_FORMAT}")
        updated_list.append(temp_dict)
    
    return updated_list


def main():
    file_diff_data = load_json(FILE_DIFF_PATH)
    eye_tracker_data = load_json(EYE_TRACKER_PATH)
    heart_tracker_data = load_json(HEART_TRACKER_PATH)

    file_diff_data = parse_files(file_diff_data)
    eye_tracker_data = parse_files(eye_tracker_data)
    heart_tracker_data = parse_files(heart_tracker_data)
    print(file_diff_data)
    
if __name__ == "__main__":
    main()