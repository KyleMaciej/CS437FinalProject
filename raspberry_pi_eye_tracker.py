import cv2

# TUTORIAL USED: https://medium.com/@amit25173/opencv-eye-tracking-aeb4f1b46aa3

def main():
    cap = cv2.VideoCapture(0, cv2.CAP_V4L2)
    while True:
        ret, frame = cap.read()
        cv2.imshow('Video Feed', frame)
        
        # Press 'q' to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()