AI-Based Snake Detection and Smart Alert System for Residential Safety

  Project Overview

The AI-Based Snake Detection and Smart Alert System is an intelligent residential safety solution that uses Artificial Intelligence (AI), Computer Vision, and Internet of Things (IoT) technologies to detect snakes and generate instant alerts.

The system uses a USB webcam to capture live video. A trained YOLO object detection model processes the video frames and identifies snakes. When a snake is detected, Python communicates with an ESP32 microcontroller through serial communication.

The ESP32 activates an LED and buzzer for local alerts and uses a SIM900A GSM module to send an SMS notification and make a voice call to the registered mobile number.

 Objectives

- Detect snakes automatically using Artificial Intelligence.
- Monitor the surrounding area through a USB webcam.
- Perform real-time snake detection using YOLO.
- Activate an LED and buzzer when a snake is detected.
- Send SMS alerts using GSM technology.
- Make automatic voice calls to notify the user.
- Improve residential safety through AI and IoT integration.

 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main application and system control |
| YOLO | AI-based snake detection |
| OpenCV | Camera handling and image processing |
| PySerial | Communication between Python and ESP32 |
| ESP32 | Hardware alert controller |
| Arduino IDE | ESP32 programming |
| SIM900A | SMS and voice-call notifications |
| Flask | Mobile live-streaming web interface |

 Hardware Components

1. NodeMCU-32S ESP32 Development Board
2. USB Webcam
3. SIM900A GSM Module
4. Buzzer
5. LED
6. 220-ohm resistor
7. SIM Card
8. Connecting wires
9. Suitable external power supply
10. Computer or laptop

 Software Requirements

- Python 3
- Arduino IDE
- OpenCV
- Ultralytics YOLO
- PySerial
- Flask
- ESP32 Board Package

 AI Model

The project uses a custom-trained YOLO object detection model.

Model filename: `yolo11n.pt`

The model analyzes the camera frames and identifies snakes based on the trained detection classes.

The detection process:

1. Capture a frame from the webcam.
2. Process the frame using OpenCV.
3. Pass the frame to the YOLO model.
4. Identify the snake class.
5. Check the detection confidence.
6. Confirm the detection and trigger the alert.

 System Architecture
 
USB Webcam
    |
    v
OpenCV
    |
    v
YOLO AI Model
    |
    v
Python Controller
    |
    v
PySerial Communication
    |
    v
ESP32 (NodeMCU-32S)
    |
    +---------- LED (GPIO 26)
    |
    +---------- Buzzer (GPIO 25)
    |
    v
SIM900A GSM Module
    |
    +---------- SMS Alert
    |
    +---------- Voice Call
```

 ESP32 Pin Configuration

The ESP32 is connected to the LED, buzzer, and SIM900A GSM module.

| Component | ESP32 Pin |
|---|---|
| LED | GPIO 26 |
| Buzzer | GPIO 25 |
| SIM900A TX | GPIO 16 (ESP32 RX) |
| SIM900A RX | GPIO 17 (ESP32 TX) |

 SIM900A Connections

- ESP32 GPIO 16 (RX) ← SIM900A TX
- ESP32 GPIO 17 (TX) → SIM900A RX
- Connect common GND.
- Provide a suitable external power supply to the SIM900A.

 Working Principle

Step 1: Camera Monitoring

The USB webcam continuously captures video from the monitored area.

 Step 2: Image Processing

OpenCV captures the video frames and prepares them for AI analysis.

 Step 3: Snake Detection

The trained YOLO model analyzes the frames and identifies the presence of a snake.

 Step 4: Python Processing

Python acts as the main controller and processes the detection result.

 Step 5: Serial Communication

When a snake is detected, Python sends the following command to the ESP32:

```python
esp32.write(b"SNAKE_ALERT\n")
```

 Step 6: ESP32 Alert Activation

The ESP32 receives the `SNAKE_ALERT` command and activates:

- LED – ON
- Buzzer – ON

 Step 7: GSM Notification

The ESP32 communicates with the SIM900A GSM module through UART.

The GSM module performs:

- SMS notification to the registered mobile number.
- Automatic voice call to the registered mobile number.

 Step 8: Safe Mode

When the Python application sends the `SAFE` command, the ESP32 switches off the LED and buzzer and resets the alert state.

 Alert Message

Example SMS notification:

```text
ALERT! Snake detected at the monitored location.
Please check immediately.
```

 Python Dependencies

Install the required Python libraries:

```bash
pip install ultralytics opencv-python pyserial flask
```

Install only the packages required by the Python files included in this repository.

 ESP32 Setup Instructions

1. Install Arduino IDE.
2. Install the ESP32 board package.
3. Open `snake_alert.ino`.
4. Select the NodeMCU-32S ESP32 board.
5. Configure the correct COM port.
6. Set the registered mobile number in the code.
7. Verify the GPIO connections.
8. Connect the ESP32 to your computer.
9. Upload the program.

**Serial communication settings:**
- COM Port: COM10 (example; verify on your computer)
- Baud Rate: 115200

The Python application and ESP32 must use the same USB serial baud rate.

The SIM900A UART baud rate is configured separately at 9600 in the example ESP32 sketch.

 Advantages

- AI-based automatic snake detection.
- Real-time camera monitoring.
- Instant local alerts through LED and buzzer.
- SMS and voice-call notifications.
- Integration of AI and IoT technologies.
- Supports remote monitoring through a web interface.

 Applications

- Residential buildings
- Gardens and backyards
- Agricultural fields
- Warehouses
- Rural areas
- Snake-prone environments

 Future Enhancements

- Improved detection accuracy.
- Mobile application integration.
- Cloud-based monitoring and notifications.
- Multiple camera integration.
- Advanced alert management.
- GPS-based location sharing.

 Project Folder Structure

```text
AI-Based-Snake-Detection-and-Alert-System/
│
├── README.md
│
├── Python/
│   ├── snake_detection.py
│   └── models/
│       └── snakemodel.pt
│
├── ESP32/
│   └── snake_alert.ino
│
├── Documentation/
│   ├── circuit_diagram.png
│   └── project_photos/
│
└── requirements.txt
```

 Important Notes

- Configure the correct mobile number before testing GSM alerts.
- Verify all ESP32 GPIO connections before uploading.
- Use an appropriate external power supply for SIM900A.
- Ensure the SIM card has active network service and SMS/call capability.
- The Python application must send `SNAKE_ALERT` to activate the alert.
- The `SAFE` command resets the alert state.
- Do not upload passwords, private credentials, or personal information to GitHub.
- Do not upload virtual environments or temporary files.

 Conclusion

The AI-Based Snake Detection and Smart Alert System combines Artificial Intelligence, Computer Vision, and IoT technologies to provide an additional layer of residential safety.

By integrating a trained YOLO model, Python, ESP32, and SIM900A GSM technology, the system detects potential snake threats and provides local and remote alerts through an LED, buzzer, SMS, and voice call.

This project demonstrates the practical application of AI and IoT for intelligent residential safety.

---

Project Title: AI-Based Snake Detection and Smart Alert System for Residential Safety

Technologies:  Python | YOLO | OpenCV | ESP32 | IoT | GSM | Flask
