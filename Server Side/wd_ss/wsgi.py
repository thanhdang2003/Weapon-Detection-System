"""
WSGI config for the Weapon Detection System (wd_ss) project.

It exposes the WSGI callable as a module-level variable named ``application``.
WSGI (Web Server Gateway Interface) is the traditional standard for Python 
web applications to communicate with web servers like Gunicorn or Apache for production.
"""

import os
from django.core.wsgi import get_wsgi_application

# Set the default Django settings module for the 'wsgi' command-line utility.
# This points the web server to your project's main settings file.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wd_ss.settings')

# Initialize the WSGI application to handle synchronous HTTP requests.
# This 'application' object is what the production web server uses 
# to talk to your Django backend.
application = get_wsgi_application()