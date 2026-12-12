import cv2
from pathlib import Path
from datetime import datetime
import json

from constants import (
    CASCADE_DIR,
    DATA_FOLDER,
    EYE_TRACKER_LOG,
    MIN_TIME_BETWEEN_RECORD,
    SPEED_THRES,
    TIME_FORMAT,
    DATE_FORMAT
)

# TUTORIAL USED: https://medium.com/@amit25173/opencv-eye-tracking-aeb4f1b46aa3
# KILL THE SCRIPT:
    #pgrep -a -u $USER python
face_cascade = cv2.CascadeClassifier(
    str(Path(CASCADE_DIR) / "haarcascade_frontalface_default.xml")
)
eye_cascade = cv2.CascadeClassifier(
    str(Path(CASCADE_DIR) / "haarcascade_eye.xml")
)


def pupil_calcs(
    log,
    normal_x,
    normal_y,
    right_now,
    current_time,
    current_date,
    prev_pupil_loc,
    prev_pupil_time,
):
    time_difference = (right_now - prev_pupil_time).total_seconds()
    if time_difference < MIN_TIME_BETWEEN_RECORD or time_difference <= 0:
        return
    
    x_diff = normal_x - prev_pupil_loc[0]
    y_diff = normal_y - prev_pupil_loc[1]
    
    distance = (x_diff**2 + y_diff**2) ** 0.5
    speed = distance / time_difference
    
    print(distance, speed)
    if (
        distance > 0.01 # IGNORE SMALL AMOUNTS OF NOISE
        and speed > SPEED_THRES
    ):
        log.write(
            json.dumps(
                {
                    "date": current_date,
                    "time": current_time,
                    "erratic_eye_movement": True
                }
            ) + "\n"
        )
        log.flush()
    
def main():
    
    cap = cv2.VideoCapture(0)
    prev_pupil_loc = None
    prev_pupil_time = None
    
    with open(f"{DATA_FOLDER}/{EYE_TRACKER_LOG}", "a", encoding='utf-8') as log:
        while True:
            ret, frame = cap.read()
            if not ret: # IF IMAGE DOESN'T LOAD WE WANT TO SKIP
                continue
            
            right_now = datetime.now()
            current_time = right_now.strftime(TIME_FORMAT)
            current_date = right_now.strftime(DATE_FORMAT)
            
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)
            
            for (x, y, w, h) in faces:
                roi_gray = gray[y:y+h, x:x+w]
                roi_color = frame[y:y+h, x:x+w]
                
                eyes = eye_cascade.detectMultiScale(roi_gray)
                for (ex, ey, ew, eh) in eyes:
                    eye_gray = roi_gray[ey:ey+eh, ex:ex+ew]
                    eye_color = roi_color[ey:ey+eh, ex:ex+ew]
                    if eye_gray.size == 0 or ew == 0 or eh == 0:
                        continue
                    blurred = cv2.GaussianBlur(eye_gray, (5, 5), 0)
                    
                    # Thresholding to isolate the pupil
                    thresh = cv2.adaptiveThreshold(blurred, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 11, 2)
                    
                    # Find contours
                    contours, _ = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
                    contours = sorted(contours, key=lambda x: cv2.contourArea(x), reverse=True)
                    
                    if contours:
                        (cx, cy), radius = cv2.minEnclosingCircle(contours[0])
                        cv2.circle(eye_color, (int(cx), int(cy)), int(radius), (255, 0, 0), 2)
                        
                        # NORMALIZE PUPIL POSITION
                        normal_x = cx / ew
                        normal_y = cy / eh
                        
                        if prev_pupil_loc is not None and prev_pupil_time is not None:
                            pupil_calcs(
                                log,
                                normal_x,
                                normal_y,
                                right_now,
                                current_time,
                                current_date,
                                prev_pupil_loc,
                                prev_pupil_time,
                            )
                            
                        prev_pupil_loc = (normal_x, normal_y)
                        prev_pupil_time = right_now
                            
            cv2.imshow('Pupil Detection', frame)     
                                        
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    cap.release()
    cv2.destroyAllWindows()
    cv2.waitKey(1)

if __name__ == "__main__":
    main()