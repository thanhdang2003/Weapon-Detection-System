from PyQt5.QtWidgets import QMainWindow, QMessageBox
from PyQt5.uic import loadUi
from detection_window import DetectionWindow

class SettingsWindow(QMainWindow):
    """
    SettingsWindow class allows the user to configure detection parameters 
    such as camera location and alert recipient details before starting the AI engine.
    """
    def __init__(self, token): 
        super(SettingsWindow, self).__init__()
        # Load the UI layout from the local directory
        loadUi('UI/settings_window.ui', self)

        # Store the authentication token received from the Login screen
        self.token = token
        
        # Pre-initialize the DetectionWindow to prepare for the transition
        self.detection_window = DetectionWindow()
        self.detection_window.token = self.token
        
        # Connect the configuration submission button to the transition logic
        self.pushButton.clicked.connect(self.go_to_detection)

        # Setup an alert popup for input validation errors
        self.popup = QMessageBox()
        self.popup.setWindowTitle("Input Error")
        self.popup.setText("Please ensure all fields are filled before proceeding.")

    def displayInfo(self):
        """
        Public method to reveal the settings interface.
        """
        self.show()

    def go_to_detection(self):
        """
        Validates user inputs and launches the real-time detection thread.
        Passes configuration data (location and receiver) to the Detection engine.
        """
        # Simple validation check to prevent empty configurations
        if self.location_input.text() == '' or self.sendTo_input.text() == "":
            self.popup.exec_()
        else:
            # Prevent multiple instances of the detection window from opening
            if self.detection_window.isVisible():
                print("Detection window is already active.")
            else:
                # Instantiate the YOLOv4 processing logic with user-defined parameters
                self.detection_window.create_detection_instance(
                    self.token, 
                    self.location_input.text(), 
                    self.sendTo_input.text()
                )
                # Initiate the video stream and AI inference
                self.detection_window.start_detection()
                
    def closeEvent(self, event):
        """
        Ensures a clean exit by stopping the AI thread if the settings window is closed.
        This prevents background processes from hanging in the system memory.
        """
        if self.detection_window.isVisible():
            # Signal the background thread to stop processing frames
            self.detection_window.detection.running = False
            self.detection_window.close()
            
        # Confirm window closure to the OS
        event.accept()