import django_filters
from django_filters import DateFilter, CharFilter
from .models import *

class DetectionFilter(django_filters.FilterSet):
    """
    DetectionFilter allows users to perform advanced searches on the UploadAlert database.
    It provides range filtering for dates and keyword searches for locations and receivers.
    """

    # Filter for alerts created on or after a specific date (Greater Than or Equal to)
    start_date = DateFilter(field_name="date_created", lookup_expr='gte')
    
    # Filter for alerts created on or before a specific date (Less Than or Equal to)
    end_date = DateFilter(field_name="date_created", lookup_expr='lte')

    # Case-insensitive search for the camera location (e.g., searching "hall" matches "Hallway")
    location = CharFilter(field_name="location", lookup_expr='icontains')
    
    # Case-insensitive search for the alert recipient's email or phone number
    alert_receiver = CharFilter(field_name="alert_receiver", lookup_expr='icontains')

    class Meta:
        # Link this FilterSet to the UploadAlert model
        model = UploadAlert
        
        # Include all model fields in the filter by default
        fields = '__all__'
        
        # Exclude internal or sensitive fields that should not be searchable via the UI
        exclude = ['customer', 'user_ID', 'image', 'uuid']