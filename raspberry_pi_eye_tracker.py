import cv2
from pathlib import Path

from constants import (
    CASCADE_DIR
)

# TUTORIAL USED: https://medium.com/@amit25173/opencv-eye-tracking-aeb4f1b46aa3
# python3 -c "from pathlib import Path; import cv2; from constants import CASCADE_DIR; p = Path(CASCADE_DIR); print('CASCADE_DIR:', p, 'exists:', p.exists()); print('face:', (p/'haarcascade_frontalface_default.xml').exists(), 'eye:', (p/'haarcascade_eye.xml').exists()); print('cv2 built-in:', cv2.data.haarcascades)"
# KILL THE SCRIPT:
    #pgrep -a -u $USER python
face_cascade = cv2.CascadeClassifier(f'{CASCADE_DIR}/haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier(f'{CASCADE_DIR}/haarcascade_eye.xml')

def main():
    while True:
        
        cap = cv2.VideoCapture(0, cv2.CAP_V4L2)
        
        if not cap.isOpened():
            raise RuntimeError("Failed to open USB camera at index 0")
        ret, frame = cap.read()
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)
        
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
            roi_gray = gray[y:y+h, x:x+w]
            roi_color = frame[y:y+h, x:x+w]
            
            # Detect eyes within the face region
            eyes = eye_cascade.detectMultiScale(roi_gray)
            for (ex, ey, ew, eh) in eyes:
                cv2.rectangle(roi_color, (ex, ey), (ex+ew, ey+eh), (0, 255, 0), 2)
        
        cv2.imshow('Eye Tracking', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    cv2.waitKey(1)

if __name__ == "__main__":
    main()