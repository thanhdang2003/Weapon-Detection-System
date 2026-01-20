from . import views
from django.urls import path
from rest_framework.authtoken import views as rest_framework_views
from django.urls import re_path as url

"""
URL Configuration for the alert upload system.
This module defines the mapping between URL paths and their corresponding 
view functions, including API endpoints for authentication and data upload.
"""

urlpatterns = [
    # Endpoint for uploading detection alerts and images.
    # Maps 'images/' to the upload_alert function in views.py.
    path('images/', views.upload_alert, name='upload_alert'),
    
    # Endpoint to obtain a REST Framework authentication token.
    # Clients (like the PyQt5 application) send credentials here to receive a 
    # secure token for subsequent API requests.
    url(r'^get_auth_token/$', rest_framework_views.obtain_auth_token, name='get_auth_token'),
]