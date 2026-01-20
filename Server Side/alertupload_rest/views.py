from alertupload_rest.serializers import UploadAlertSerializer
from rest_framework.response import Response    
from rest_framework.decorators import api_view
from django.http import JsonResponse
from threading import Thread
from django.core.mail import send_mail
import re
import threading
from twilio.rest import Client
from django.conf import settings

def start_new_thread(function):
    """
    Decorator to run a function in a new background thread.
    This prevents time-consuming tasks (like sending emails) from blocking 
    the main application response.
    """
    def decorator(*args, **kwargs):
        t = threading.Thread(target=function, args=args, kwargs=kwargs)
        t.daemon = True # Thread exits when the main process exits
        t.start()
    return decorator

@api_view(['POST'])
def upload_alert(request):
    """
    Primary API endpoint to receive weapon detection data from the AI client.
    Validates data via Serializer and triggers the notification workflow.
    """
    # Initialize the serializer with incoming POST data (image, location, etc.)
    serializer = UploadAlertSerializer(data=request.data)

    if serializer.is_valid():
        # Save the alert record to the database
        serializer.save()
        # Route the alert to the appropriate contact method (Email or SMS)
        identify_email_sms(serializer)
    else:
        # Return a 400 Bad Request error if data validation fails
        return JsonResponse({'error': 'Unable to process data!'}, status=400)
    
    # Return the authorization header to confirm receipt to the client
    return Response(request.META.get('HTTP_AUTHORIZATION'))

def identify_email_sms(serializer):
    """
    Determines if the receiver's contact info is an email address or a phone number.
    Uses Regular Expressions (Regex) for pattern matching.
    """
    # Regex for standard email format validation
    if(re.search('^[a-z0-9]+[\._]?[a-z0-9]+[@]\w+[.]\w{2,3}$', serializer.data['alert_receiver'])):
        print("Valid Email Address")
        send_email(serializer)
    # Regex for international phone number format
    elif re.compile("[+3706][0-9]{7}").match(serializer.data['alert_receiver']):
        print("Valid Phone Number")
        send_sms(serializer)
    else:
        print("Invalid Email Address or Phone Number")

@start_new_thread
def send_email(serializer):
    """
    Sends an alert email asynchronously.
    The message includes a generated URL to view the detected weapon frame.
    """
    send_mail(
        'Weapon Detected!',
        prepare_alert_message(serializer),
        'noreply.weapon.detection@gmail.com', # Sender email
        [serializer.data['alert_receiver']],
        fail_silently=False,
    )

@start_new_thread
def send_sms(serializer):
    """
    Sends an alert SMS via the Twilio API service.
    Authentication details are pulled from Django's settings.py for security.
    """
    client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)

    message = client.messages.create(
        body=prepare_alert_message(serializer),
        from_=settings.TWILIO_PHONE_NUMBER,
        to=serializer.data['alert_receiver']
    )

def prepare_alert_message(serializer):
    """
    Constructs the alert message string.
    Extracts the image filename to create a direct link to the alert web page.
    """
    image_path = serializer.data['image'] 
    # Extract filename from the image path (e.g., 'saved_frame/uuid.jpg')
    filename = image_path.split("/")[-1]  
    # Remove the file extension to get the unique ID (UUID)
    uuid = filename.split(".")[0]          
    # Generate the web URL where the security officer can view the alert
    url = f"http://127.0.0.1:8000/alert/{uuid}/"

    return f"A weapon has been detected by the Weapon Detection System. View the alert image at: {url}"

def split(value, key):
    """
    Utility function to split strings based on a specific key.
    """
    return str(value).split(key)