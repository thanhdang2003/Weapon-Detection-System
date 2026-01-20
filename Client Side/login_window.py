from PyQt5.QtWidgets import QMainWindow, QMessageBox
from PyQt5.uic import loadUi
from settings_window import SettingsWindow
import webbrowser
import requests
import json

class LoginWindow(QMainWindow):
    """
    LoginWindow class manages the user authentication process.
    It serves as the entry point for the application, verifying credentials
    against the Django REST backend.
    """
    def __init__(self): 
        super(LoginWindow, self).__init__()
        # Load the UI layout designed in Qt Designer
        loadUi('UI/login_window.ui', self)
        
        # Connect buttons to their corresponding functional methods
        self.register_button.clicked.connect(self.go_to_register_page)
        self.login_button.clicked.connect(self.login)
        
        # Initialize a persistent popup window for displaying error messages
        self.popup = QMessageBox()
        self.popup.setWindowTitle("Authentication Failed")

        # Display the login interface upon initialization
        self.show()
    
    def go_to_register_page(self):
        """
        Opens the default web browser to the registration page.
        """
        webbrowser.open('http://127.0.0.1:8000/register/')

    def login(self):
        """
        Retrieves user input and sends a POST request to the server to obtain
        an authentication token.
        """
        try:
            # Endpoint for the Django REST Framework token authentication
            url = 'http://127.0.0.1:8000/api/get_auth_token/'
            
            # Send credentials via a POST request
            response = requests.post(url, data={
                'username': self.username_input.text(), 
                'password': self.password_input.text()
            })
            
            # Check if the server granted access (HTTP 200 OK)
            if response.ok:
                # Parse the JSON response to extract the security token
                json_response = response.json() 
                self.open_settings_window(json_response['token'])
            else:
                # Handle invalid credentials or unauthorized access
                self.popup.setText("Invalid Username or Password. Please try again.")
                self.popup.exec_()
                
        except requests.exceptions.ConnectionError:
            # Handle cases where the backend server is unreachable
            self.popup.setText("Unable to connect to the server. Please check your connection.")
            self.popup.exec_()
        except Exception as e:
            # Log unexpected logic errors to the console for debugging
            print(f"Application Logic Error: {e}")

    def open_settings_window(self, token):
        """
        Transitions the user from the Login screen to the Settings screen.
        :param token: The unique session token required for future API requests.
        """
        # Initialize the next window with the acquired session token
        self.settings_window = SettingsWindow(token)
        self.settings_window.displayInfo()
        
        # Close the current login window
        self.close()