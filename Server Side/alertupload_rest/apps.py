from django.apps import AppConfig

class AlertuploadRestConfig(AppConfig):
    """
    Configuration class for the 'alertupload_rest' application.
    This class handles the application-level settings and metadata within the Django project.
    """

    # Specifies the type of auto-generated primary key to use for models in this app.
    # BigAutoField is a 64-bit integer, which is the standard for modern Django projects.
    default_auto_field = 'django.db.models.BigAutoField'
    
    # The full Python path to the application. 
    # This name must be unique within the entire Django project's INSTALLED_APPS.
    name = 'alertupload_rest'