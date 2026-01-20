from PyQt5.QtCore import QThread, Qt, pyqtSignal
from PyQt5.QtGui import QImage
import cv2
import numpy as np
import time
import requests

class Detection(QThread):
    """
    Detection class runs as a separate thread to handle heavy AI processing
    without freezing the main PyQt5 GUI.
    """
    
    # Signal to send the processed frame back to the UI thread
    changePixmap = pyqtSignal(QImage)

    def __init__(self, token, location, receiver):
        super(Detection, self).__init__()
        self.token = token
        self.location = location
        self.receiver = receiver
        self.running = True

    def run(self):
        """
        Main execution loop for the detection thread.
        Loads the YOLOv4 model and processes the camera stream.
        """
        # Load YOLOv4 network configuration and pre-trained weights
        net = cv2.dnn.readNet("weights/yolov4.weights", "cfg/yolov4.cfg")
        classes = []

        # Load object class names (e.g., 'pistol', 'knife')
        with open("obj.names", "r") as f:
            classes = [line.strip() for line in f.readlines()]

        # Identify output layer names for inference
        layer_names = net.getLayerNames()
        output_layers = [layer_names[i - 1] for i in net.getUnconnectedOutLayers()]
        
        # Generate random colors for different bounding boxes
        colors = np.random.uniform(0, 255, size=(len(classes), 3))

        font = cv2.FONT_HERSHEY_PLAIN
        starting_time = time.time()

        # Initialize webcamera (0 is typically the default integrated camera)
        cap = cv2.VideoCapture(0)    

        while self.running:
            ret, frame = cap.read()

            if ret:
                height, width, channel = frame.shape

                # Pre-process image: resize to 416x416, normalize pixels, and swap RB channels
                blob = cv2.dnn.blobFromImage(frame, 0.00392, (416, 416), (0, 0, 0), True, crop=False)
                net.setInput(blob)
                
                # Perform forward pass to get detection results
                outs = net.forward(output_layers)

                class_ids = []
                confidences = []
                boxes = []

                # Parse detection results from the output layers
                for out in outs:
                    for detection in out:
                        scores = detection[5:]
                        class_id = np.argmax(scores)
                        confidence = scores[class_id]

                        # Filter detections by confidence threshold (80%)