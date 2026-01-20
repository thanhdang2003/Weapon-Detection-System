# 🛡️ Tutorial: Building a Real-Time Weapon Detection System
### Part 1 - Finished Project Documentation

This repository contains the complete source code and technical documentation for a fully functional **Weapon Detection System**.  This project integrates Deep Learning for object detection with a robust Web Backend for incident management and real-time alerting. 

> **Note:** This documentation serves as a comprehensive guide for the finished project. While there is no concluding video, the steps below provide a complete walkthrough of the system's architecture, 9-class detection capabilities, and setup process.

---

## 🎯 Detection Scope
The system is trained to identify **9 distinct categories** of weapons with high precision using a custom-trained YOLOv4 model:

| Class ID | Weapon Category | Class ID | Weapon Category |
| :--- | :--- | :--- | :--- |
| 1 | **Automatic Rifle** | 6 | **Shotgun** |
| 2 | **Bazooka** | 7 | **SMG** (Submachine Gun) |
| 3 | **Grenade Launcher** | 8 | **Sniper** |
| 4 | **Handgun** (Pistols) | 9 | **Sword** |
| 5 | **Knife** (Shanks) | | |

---

## 🛠 Technical Architecture

The system is built on a distributed architecture consisting of three core modules:

### 1. AI Inference Engine (YOLOv4)
* **Framework:** OpenCV DNN Module.
* **Model:** YOLOv4 trained on a custom dataset of 9 weapon classes.
* **Function:** Processes live frames, identifies threats, and calculates confidence scores.

### 2. Desktop Monitoring Client (PyQt5)
* **UI:** User-friendly dashboard for security officers. 
* **Multi-threading:** Uses `QThread` to ensure the UI remains responsive while the AI processes high-resolution video streams.
* **API Client:** Securely transmits detection frames to the remote server.

### 3. Management Backend (Django)
* **Framework:** Django 5.2 & Django REST Framework (DRF).
* **Database:** Centralized logging of all security incidents.
* **Alert Pipeline:** Instant **Email (SMTP)** and **SMS (Twilio)** dispatch upon threat confirmation.

---

## 📂 Project Structure

```text
Weapon-Detection-System/
├── Client Side/        # AI logic, PyQt5 Windows (Login, Detection, Settings)
│   └── weights/        # Directory for yolov4.weights and yolov4.cfg
├── Server Side/        # Django project, REST API, and Notification views
├── yolo_training/      # Configuration files and scripts for model training
└── requirements.txt    # List of dependencies (OpenCV, PyQt5, Django, etc.)
```

---

## ⚙️ Installation & Setup

### 1. Environment Setup

Clone the repository and install the required Python libraries:

```bash
git clone https://github.com/thanhdang2003/Weapon-Detection-System.git
cd "Weapon-Detection-System"
pip install -r requirements.txt
```

### 2. Configure Credentials

Create a `.env` file in the `Server Side/` directory to manage your secrets:

```env
SECRET_KEY=your_django_secret_key
EMAIL_HOST_USER=your_email@gmail.com
EMAIL_HOST_PASSWORD=your_app_password
TWILIO_ACCOUNT_SID=your_sid
TWILIO_AUTH_TOKEN=your_token
```

### 3. Initialize the Backend

```bash
cd "Server Side"
python manage.py migrate
python manage.py runserver
```

### 4. Launch the AI Client

**Download Weights:** Download the necessary `.weights` and `.cfg` files from this link: 

👉 [**Google Drive - Model Weights**](https://drive.google.com/drive/folders/1AjK0HMtimBEeWHc3yoo334FBwRUrBNtn?fbclid=IwZXh0bgNhZW0CMTAAAR0dfDE4hdOrwN33Vd0FrDLLO540sdW38K0G0FWJkgU2P8JcwNSUpWh9y7c_aem_zqC7uxKlgvTemW8WI1Qwyg)

Place the downloaded files into the `Client Side/weights/` folder.

**Run the desktop application:**

```bash
cd "Client Side"
python main.py
```

---

## 🔄 System Workflow (How to Use)

| Step | Action | Description |
|: ----:|:-------|:------------|
| 1️⃣ | **Authentication** | Open the Desktop Client and log in with your authorized account. |
| 2️⃣ | **Detection** | Click the **Start Camera** button. The PyQt5 client will begin analyzing frames in real-time. |
| 3️⃣ | **Trigger** | If any of the 9 weapon types are detected with >50% confidence, the system captures the current frame. |
| 4️⃣ | **Alerting** | The client sends the image and metadata to the Django Server via the API. |
| 5️⃣ | **Notification** | The server saves the record and immediately sends an **SMS via Twilio** and an **Email** with the captured frame to the registered security contacts. |
