from datetime import datetime
import json
import statistics

from constants import (
    FILE_DIFF_LOG,
    EYE_TRACKER_LOG,
    HEART_TRACKER_LOG,
    EVENT_LOG,
    DATA_FOLDER,
    DATE_FORMAT,
    TIME_FORMAT,
    DATA_KEYS,
    TIME_KEY,
    DATE_KEY,
    MINUTE_WINDOW,
    HEART_RATE_WINDOW,
    HR_SPIKE_DIFF,
)

FILE_DIFF_PATH = f"{DATA_FOLDER}/{FILE_DIFF_LOG}"
EYE_TRACKER_PATH = f"{DATA_FOLDER}/{EYE_TRACKER_LOG}"
HEART_TRACKER_PATH = f"{DATA_FOLDER}/{HEART_TRACKER_LOG}"

def load_json(path):
    
    output_list = []
    try:
        with open(path, "r",encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    output_list.append(json.loads(line))
                except:
                    continue
    except:
        return []
    return output_list


def parse_files(dict_list):
    
    updated_list = []
    for row in dict_list:
        temp_dict = {}
        for key in DATA_KEYS:
            value = row.get(key, None)
            if value is None:
                continue
            if key == "bpm":
                value_list = [int(word) for word in value.split(":") if word.isdigit()]
                if value_list:
                    temp_dict[key] = value_list[0]
            else:
                temp_dict[key] = value
        
        # WE WANT TO CREATE DATETIME OBJECTS SO IT'S EASY TO COMPARE
        temp_dict["datetime"] = datetime.strptime(f"{row[DATE_KEY]} {row[TIME_KEY]}", f"{DATE_FORMAT} {TIME_FORMAT}")
        updated_list.append(temp_dict)
    
    return updated_list


def get_events(file):
    file_diff_data = load_json(FILE_DIFF_PATH)
    eye_tracker_data = load_json(EYE_TRACKER_PATH)
    heart_tracker_data = load_json(HEART_TRACKER_PATH)

    file_diff_data = parse_files(file_diff_data)
    eye_tracker_data = parse_files(eye_tracker_data)
    heart_tracker_data = parse_files(heart_tracker_data)
    
    for file_diff in file_diff_data:
        
        time_of_file_change = file_diff['datetime']
        
        nearby_eye_events = [
            item for item in eye_tracker_data
            if (abs((time_of_file_change - item['datetime']).seconds) / 60) < MINUTE_WINDOW
        ]
        
        nearby_heart_events = [
            item['bpm'] for item in heart_tracker_data
            if (abs((time_of_file_change - item['datetime']).seconds) / 60) < MINUTE_WINDOW
        ]
        
        nearby_heart_rate_baseline = [
            item['bpm'] for item in heart_tracker_data
            if (abs((time_of_file_change - item['datetime']).seconds) / 60) < HEART_RATE_WINDOW
        ]
        
        baseline_bpm = statistics.mean(nearby_heart_rate_baseline) if len(nearby_heart_rate_baseline) > 3 else None
        max_bpm = max(nearby_heart_events) if nearby_heart_events else None
        
        hr_spike = False
        if max_bpm is not None and baseline_bpm is not None:
            hr_spike = (max_bpm - baseline_bpm) >= HR_SPIKE_DIFF
        elif max_bpm is not None:
            hr_spike = max_bpm >= 100.0
        
        eye_spike = len(nearby_eye_events) > 0
        
        if hr_spike or eye_spike:
            reasons = []
            if hr_spike:
                reasons.append("hr_spike")
            if eye_spike:
                reasons.append("erratic_eye")
            
            right_now = datetime.now()
            current_time = right_now.strftime(TIME_FORMAT)
            current_date = right_now.strftime(DATE_FORMAT)
            
            file.write(
                json.dumps(
                    {
                        "file": file_diff['file'],
                        "lines_changed": file_diff['lines_changed'],
                        "date": current_date,
                        "time": current_time,
                        "reasons": reasons,
                        "eye_hits": len(nearby_eye_events),
                        "max_nearby_bpm": max_bpm,
                        "baseline_bpm": round(baseline_bpm, 1) if baseline_bpm is not None else None,
                    }
                ) + "\n"
            )
            file.flush()

def main():
    
    with open(f"{DATA_FOLDER}/{EVENT_LOG}", "a",encoding="utf-8") as f:
        get_events(f)
   
if __name__ == "__main__":
    main()