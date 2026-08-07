



import cv2
import winsound
import time

# 1. Load Haar Cascades
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')

# 2. Initialize Camera with DirectShow (Prevents the Black Screen/Hang on Windows)
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

# 3. Force Video Format (Standard MJPG usually wakes up the sensor)
cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

# Check if camera opened
if not cap.isOpened():
    print("Error: Could not open webcam. Check Privacy Settings.")
    exit()

print("Camera starting... Please wait 2 seconds.")
time.sleep(2) # Give hardware time to adjust brightness

eye_closed_frames = 0
ALERT_THRESHOLD = 15 # Number of frames with closed eyes to trigger alarm

while True:
    ret, frame = cap.read()
    
    # Safety check: If frame is empty, skip this loop iteration
    if not ret or frame is None:
        continue

    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # 4. Detect Faces (Made more sensitive with 1.1 and 3)
    faces = face_cascade.detectMultiScale(gray, 1.1, 3, minSize=(100, 100))

    if len(faces) == 0:
        cv2.putText(frame, "No Face Detected", (10, 30), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

        roi_gray = gray[y:y + h, x:x + w]
        roi_color = frame[y:y + h, x:x + w]

        # 5. Detect Eyes
        eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 3)

        for (ex, ey, ew, eh) in eyes:
            cv2.rectangle(roi_color, (ex, ey), (ex + ew, ey + eh), (0, 255, 0), 2)

        # 6. Drowsiness Logic
        if len(eyes) < 2:
            eye_closed_frames += 1
        else:
            eye_closed_frames = 0

        if eye_closed_frames >= ALERT_THRESHOLD:
            cv2.putText(frame, "DROWSINESS ALERT!", (x, y - 20),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 3)
            # Beep sound (Frequency 2000Hz, Duration 200ms)
            winsound.Beep(2000, 200)

    # Show the video feed
    cv2.imshow("Driver Drowsiness Detection", frame)

    # Press ESC to exit
    if cv2.waitKey(1) & 0xFF == 27:
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()