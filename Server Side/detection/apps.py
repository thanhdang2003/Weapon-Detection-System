from django.apps import AppConfig

class DetectionConfig(AppConfig):
    """
    Configuration class for the 'detection' application.
    This class handles application-level settings and metadata required 
    for Django to recognize and initialize the app.
    """

    # Specifies the type of auto-generated primary key to use for models in this app.
    # BigAutoField is a 64-bit integer, which is the default for modern Django projects
    # to support a high volume of database entries.
    default_auto_field = 'django.db.models.BigAutoField'
    
    # The unique name of the application as defined in the Python path.
    # This must match the folder name and be unique across INSTALLED_APPS.
    name = 'detection'