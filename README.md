# Driver Drowsiness Detection System

A Python-based Driver Drowsiness Detection System that detects signs of driver fatigue in real time using computer vision. The system monitors the driver's eyes through a webcam and plays an alarm when drowsiness is detected.

## 📌 Features

- Real-time face detection
- Eye Aspect Ratio (EAR) based drowsiness detection
- Alarm sound when prolonged eye closure is detected
- Live webcam monitoring
- Simple and beginner-friendly implementation

## 🛠 Technologies Used

- Python
- OpenCV
- dlib
- NumPy
- SciPy
- imutils
- pygame

## 📂 Project Structure

```
Drowsiness-Detection-System/
│── drowsiness.py
│── alarm.wav
│── README.md
│── .gitignore
```

> **Note:** The `shape_predictor_68_face_landmarks.dat` file is not included in this repository because it is a large pretrained model file.

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/YourUsername/Drowsiness-Detection-System.git
cd Drowsiness-Detection-System
```

### Install dependencies

```bash
pip install opencv-python dlib imutils scipy numpy pygame
```

### Download the pretrained model

Download the `shape_predictor_68_face_landmarks.dat` file from the official dlib model repository and place it in the project folder.

## ▶️ Run the Project

```bash
python drowsiness.py
```

## 📸 How It Works

1. Opens the webcam.
2. Detects the driver's face.
3. Tracks eye landmarks.
4. Calculates the Eye Aspect Ratio (EAR).
5. If the eyes remain closed for a certain duration, an alarm is triggered.

## 🎯 Learning Objectives

This project was developed to learn:

- Computer Vision
- Facial Landmark Detection
- Python Programming
- OpenCV
- Real-time Image Processing

## 👨‍💻 Author

**Mukundraj Dhumal**

Engineering Student | AI & ML Enthusiast

GitHub: https://github.com/dhumalmukundraj-max

LinkedIn: https://www.linkedin.com/in/mukundraj
---

⭐ If you found this project useful, consider giving it a star!