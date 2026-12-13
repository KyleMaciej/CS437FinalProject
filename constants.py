PATH_TO_REPO ="/mnt/pc_files"
# JSON FILES:
FILE_DIFF_LOG = 'file_diff.jsonl'
EYE_TRACKER_LOG = 'eye_tracker.jsonl'
HEART_TRACKER_LOG = 'heart_rate_tracker.jsonl'
EVENT_LOG = 'combined_record.jsonl'
# DATA FOLDER
DATA_FOLDER = "data"
# DATE AND TIME FORMATS:
DATE_FORMAT = "%m/%d/%Y"
TIME_FORMAT = "%H:%M:%S"
# CONSTANTS FOR EYE TRACKING
CASCADE_DIR = "/usr/share/opencv4/haarcascades"
MIN_TIME_BETWEEN_RECORD = 1
SPEED_THRES = 2.5
DISTANCE_THRES = 0.1
# KEYS FROM DIFFERENT SOURCES:
DATE_KEY = "date"
TIME_KEY = "time"
DATA_KEYS = ["message", "bpm", "erratic_eye_movement", "file", "lines_changed"]
# CONSOLIDATION TIME
MINUTE_WINDOW = 2  # 2 minute window of comparing records
HEART_RATE_WINDOW = 10 # rolling window to measure heart baseline
HR_SPIKE_DIFF = 15 # BPM difference for stress


[item for item in list_item for list_item in lists]
