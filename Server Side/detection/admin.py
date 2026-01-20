from django.contrib import admin
from detection.models import UploadAlert

"""
Admin configuration for the 'detection' application.
This file registers models to the Django Admin interface, allowing 
administrators to manage, view, and delete weapon detection logs and images.
"""

# Register the UploadAlert model to the Django Admin site.
# Once registered, security officers or administrators can log in to the 
# /admin panel to review all captured weapon detection events.
admin.site.register(UploadAlert)
