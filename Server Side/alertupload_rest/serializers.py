from rest_framework import serializers
from detection.models import UploadAlert    

class UploadAlertSerializer(serializers.ModelSerializer):
    """
    Serializer class for the UploadAlert model.
    It converts model instances into JSON format for the API response
    and validates incoming data for weapon detection alerts.
    """

    class Meta:
        # Link this serializer to the UploadAlert model
        model = UploadAlert
        
        # Define the specific fields to be included in the JSON representation
        # 'pk' is the primary key (unique ID) of the alert record
        # 'image' represents the captured frame containing the detected weapon
        # 'user_ID' links the alert to the authenticated user/token
        # 'location' specifies where the detection occurred (e.g., Camera 01)
        # 'date_created' provides the timestamp of the alert
        # 'alert_receiver' contains contact info for notifications (e.g., security email)
        fields = (
            'pk', 
            'image', 
            'user_ID', 
            'location', 
            'date_created', 
            'alert_receiver'
        )