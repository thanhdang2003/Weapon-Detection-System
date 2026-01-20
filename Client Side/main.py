from PyQt5.QtWidgets import QApplication
import sys
from login_window import LoginWindow

"""
Main entry point for the Weapon Detection System application.
This script initializes the PyQt5 application and launches the primary login interface.
"""

# 1. Initialize the GUI application
# sys.argv allows the application to handle command-line arguments if needed.
app = QApplication(sys.argv)

# 2. Instantiate and display the Login Window
# This serves as the initial screen of the application.
mainwindow = LoginWindow()

# 3. Start the application's main event loop
try:
    # app.exec_() starts the event loop and waits until the user closes the application.
    # sys.exit() ensures the Python interpreter exits cleanly by returning the status code.
    sys.exit(app.exec_())
except:
    # Handle graceful exit if the event loop is interrupted
    print("Exiting the application...")