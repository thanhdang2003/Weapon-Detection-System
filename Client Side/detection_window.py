from PyQt5.QtWidgets import QMainWindow
from PyQt5.uic import loadUi
from PyQt5.QtCore import pyqtSlot
from PyQt5.QtGui import QImage, QPixmap
from detection import Detection

class DetectionWindow(QMainWindow):
    """
    DetectionWindow class handles the UI for the real-time weapon detection interface.
    It displays the processed camera feed and manages the detection lifecycle.
    """
    def __init__(self):
        super(DetectionWindow, self).__init__()
        # Load the pre-designed UI file from the UI directory
        loadUi('UI/detection_window.ui', self)  
        
        # Connect the stop button's click event to the window's close function
        self.stop_detection_button.clicked.connect(self.close)

    def create_detection_instance(self, token, location, receiver):
        """
        Initializes the core Detection thread with the necessary server credentials and metadata.
        :param token: Security token for backend API authentication
        :param location: The physical or logical location of the camera sensor
        :param receiver: The notification recipient info (e.g., email or SMS)
        """
        self.detection = Detection(token, location, receiver)
        
    @pyqtSlot(QImage)   
    def setImage(self, image):
        """
        Slot function that updates the GUI label with a new frame from the detection thread.
        Converts QImage to QPixmap for display on a QLabel.
        """
        self.label_detection.setPixmap(QPixmap.fromImage(image))   

    def start_detection(self):
        """
        Establishes signal-slot connections and launches the YOLOv4 detection thread.
        Shows the detection window to the user.
        """
        # Connect the thread's signal to the local setImage method
        self.detection.changePixmap.connect(self.setImage)
        
        # Start the background detection thread (YOLO processing)
        self.detection.start()
        
        # Display the window
        self.show()

    def closeEvent(self, event):
        """
        Overrides the default close event to ensure a graceful shutdown.
        Sets the thread's running flag to False to stop detection before closing.
        """
        # Stop the detection loop safely
        self.detection.running = False
        
        # Accept the event to finalize window closure
        event.accept()