#!/usr/bin/env python
"""
Django's command-line utility for administrative tasks.
This script acts as the entry point for managing the Weapon Detection System backend,
enabling tasks such as running the server, making migrations, and creating superusers.
"""
import os
import sys

def main():
    """
    Run administrative tasks.
    Configures the environment and executes commands passed via the terminal.
    """
    # Link the command-line utility to the project's specific settings file.
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wd_ss.settings')
    
    try:
        # Import the core Django management function.
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        # Provide helpful error messaging if Django is not found in the current environment.
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
        
    # Execute the command provided in the terminal (e.g., 'python manage.py runserver')
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    # Initialize the management utility.
    main()