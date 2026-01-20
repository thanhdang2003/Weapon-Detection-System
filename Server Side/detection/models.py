import os
import uuid
from django.db import models
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver
from rest_framework.authtoken.models import Token
from django.contrib.auth.models import User

def scramble_upload_filename(instance, filename):
    """
    Generates a unique, randomized filename for uploaded images using UUID4.
    This prevents filename collisions and hides original file metadata.
    
    :param instance: The model instance where the file is being saved.
    :param filename: The original name of the uploaded file.
    :return: A string containing a unique UUID and the original file extension.
    """
    # Extract the file extension (e.g., .jpg, .png)
    extension = filename.split(".")[-1]
    
    # Generate a unique identifier and append the extension
    return "{}.{}".format(uuid.uuid4(), extension)

class UploadAlert(models.Model):
    """
    Database model to store weapon detection alert information, 
    including the captured image, location, and recipient.
    """
    # Stores the captured frame; filenames are scrambled for security and organization
    image = models.ImageField("Upload image", upload_to=scramble_upload_filename)
    
    # Links the alert to a specific authentication token
    # CASCADE ensures that if a token is deleted, its associated alerts are also removed
    user_ID = models.ForeignKey(Token, on_delete=models.CASCADE)
    
    # Contact information for the alert (e.g., email address or phone number)
    alert_receiver = models.CharField(max_length=200)
    
    # Physical or logical location of the camera that triggered the alert
    location = models.CharField(max_length=200)
    
    # Automatically records the date and time when the alert entry is created
    date_created = models.DateTimeField(auto_now_add=True)

@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_auth_token(sender, instance=None, created=False, **kwargs):
    """
    A Django Signal receiver that automatically creates a REST API Token 
    whenever a new User instance is saved to the database.
    """
    if created:
        # Create a matching Token for the newly registered user
        Token.objects.create(user=instance)