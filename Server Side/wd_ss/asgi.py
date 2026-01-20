"""
ASGI config for the Weapon Detection System (wd_ss) project.

It exposes the ASGI callable as a module-level variable named ``application``.
ASGI is used for asynchronous web services, providing a standard for apps 
that require long-lived connections like WebSockets or real-time streaming.
"""

import os
from django.core.asgi import get_asgi_application

# Set the default Django settings module for the 'asgi' command-line utility.
# This points to the main settings file of your Weapon Detection backend.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wd_ss.settings')

# Initialize the ASGI application to handle incoming asynchronous requests.
application = get_asgi_application()