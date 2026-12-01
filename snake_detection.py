import cv2
import serial
import time
from ultralytics import YOLO

# ============================================================
# SETTINGS
# ============================================================

MODEL_PATH = "../models/snakemodel.pt"

# Change this to the COM port of your NodeMCU-32S
ESP32_PORT = "COM10"

BAUD_RATE = 115200

# Detection confidence
CONFIDENCE_THRESHOLD = 0.80

# Number of consecutive frames required
REQUIRED_DETECTIONS = 3

# Time between alerts
ALERT_COOLDOWN = 60


# ============================================================
# LOAD YOLO MODEL
# ============================================================

print("Loading snake detection model...")

model = YOLO(MODEL_PATH)

print("Model loaded successfully.")


# ============================================================
# CONNECT ESP32
# ============================================================

print("Connecting to ESP32...")

try:
    esp32 = serial.Serial(
        port=ESP32_PORT,
        baudrate=BAUD_RATE,
        timeout=1
    )

    time.sleep(2)

    print("ESP32 connected successfully.")

except serial.SerialException as e:

    print("ERROR: Could not connect to ESP32.")
    print(e)

    exit()


# ============================================================
# OPEN USB WEBCAM
# ============================================================

print("Opening USB camera...")

camera = cv2.VideoCapture(0)

if not camera.isOpened():

    print("ERROR: Could not open USB camera.")

    esp32.close()

    exit()

print("Camera opened successfully.")


# ============================================================
# VARIABLES
# ============================================================

consecutive_detections = 0

last_alert_time = 0

alert_sent = False


# ============================================================
# SEND ALERT TO ESP32
# ============================================================

def send_snake_alert():

    global last_alert_time
    global alert_sent

    current_time = time.time()

    # Prevent repeated alerts
    if current_time - last_alert_time < ALERT_COOLDOWN:

        print("Alert cooldown active.")

        return

    print()
    print("========================================")
    print("        SNAKE DETECTED!")
    print("========================================")

    # Send command to ESP32
    esp32.write(b"SNAKE_ALERT\n")
    esp32.flush()

    print("SNAKE_ALERT command sent to ESP32.")

    last_alert_time = current_time

    alert_sent = True


# ============================================================
# MAIN LOOP
# ============================================================

print()
print("========================================")
print(" AI SNAKE DETECTION SYSTEM")
print("========================================")
print("Camera       : USB Webcam")
print("Model        : snakemodel.pt")
print("ESP32        : " + ESP32_PORT)
print("Confidence   : ", CONFIDENCE_THRESHOLD)
print("========================================")
print("Press Q to quit.")
print()


while True:

    # --------------------------------------------------------
    # READ CAMERA FRAME
    # --------------------------------------------------------

    ret, frame = camera.read()

    if not ret:

        print("ERROR: Failed to read camera frame.")

        break


    # --------------------------------------------------------
    # YOLO DETECTION
    # --------------------------------------------------------

    results = model(
        frame,
        conf=CONFIDENCE_THRESHOLD,
        verbose=False
    )


    snake_found = False

    highest_confidence = 0.0


    # --------------------------------------------------------
    # PROCESS DETECTIONS
    # --------------------------------------------------------

    for result in results:

        boxes = result.boxes

        if boxes is None:
            continue


        for box in boxes:

            confidence = float(box.conf[0])

            if confidence >= CONFIDENCE_THRESHOLD:

                snake_found = True

                if confidence > highest_confidence:

                    highest_confidence = confidence


    # --------------------------------------------------------
    # CONSECUTIVE FRAME CONFIRMATION
    # --------------------------------------------------------

    if snake_found:

        consecutive_detections += 1

    else:

        consecutive_detections = 0

        # Allow a new detection after snake disappears
        alert_sent = False


    # --------------------------------------------------------
    # DISPLAY DETECTION
    # --------------------------------------------------------

    annotated_frame = results[0].plot()


    if snake_found:

        cv2.putText(
            annotated_frame,
            f"SNAKE DETECTED: {highest_confidence:.2f}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            2
        )

        cv2.putText(
            annotated_frame,
            f"Confirming... {consecutive_detections}/{REQUIRED_DETECTIONS}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 0, 255),
            2
        )


    # --------------------------------------------------------
    # CONFIRMED SNAKE
    # --------------------------------------------------------

    if (
        consecutive_detections >= REQUIRED_DETECTIONS
        and not alert_sent
    ):

        send_snake_alert()


    # --------------------------------------------------------
    # SHOW CAMERA
    # --------------------------------------------------------

    cv2.imshow(
        "AI Snake Detection",
        annotated_frame
    )


    # --------------------------------------------------------
    # QUIT
    # --------------------------------------------------------

    key = cv2.waitKey(1) & 0xFF

    if key == ord("q"):

        print("Stopping system...")

        break


# ============================================================
# CLEANUP
# ============================================================

camera.release()

cv2.destroyAllWindows()

if esp32.is_open:

    esp32.close()

print("System stopped.")