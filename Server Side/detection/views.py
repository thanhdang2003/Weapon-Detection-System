from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages 
from .forms import CreateUserForm
from rest_framework.authtoken.models import Token
from django.contrib.auth.decorators import login_required
from .filters import DetectionFilter
from .models import UploadAlert
 
def LoginPage(request):
    """
    Handles user authentication for the web interface.
    Redirects already authenticated users to the home dashboard.
    """
    if request.user.is_authenticated:
        return redirect('home')
    else:
        if request.method == 'POST':
            # Extract credentials from the submitted POST request
            username = request.POST.get('username')
            password = request.POST.get('password')
            
            # Verify credentials against the User database
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                # Establish a session for the valid user
                login(request, user)
                return redirect('home')
            else:
                # Return an error message to the UI if authentication fails
                messages.info(request, 'Username or Password is incorrect')
        
        context = {}
        return render(request, 'detection/login.html', context)

def registerPage(request):
    """
    Manages the creation of new user accounts.
    Uses a custom form to ensure mandatory email registration.
    """
    if request.user.is_authenticated:
        return redirect('home')
    else:
        form = CreateUserForm()
        if request.method == 'POST':
            form = CreateUserForm(request.POST)
            if form.is_valid():
                # Persist the new user to the database
                form.save()
                user = form.cleaned_data.get('username')
                messages.success(request, f'Account was successfully created for {user}')
                return redirect('login')
        
        context = {'form': form}
        return render(request, 'detection/register.html', context)

@login_required(login_url='login')
def home(request):
    """
    Displays the main dashboard with detection logs.
    Restricted to authenticated users only.
    """
    # Retrieve the unique API token associated with the logged-in user
    token = Token.objects.get(user=request.user)
    
    # Filter detection records specifically for the current user's token
    uploadAlert = UploadAlert.objects.filter(user_ID=token)
    
    # Apply search filters (date, location) to the queryset
    myFilter = DetectionFilter(request.GET, queryset=uploadAlert)
    uploadAlert = myFilter.qs   
    
    context = {'myFilter': myFilter, 'uploadAlert': uploadAlert}
    return render(request, 'detection/dashboard.html', context)

def logoutUser(request):
    """
    Terminates the current user session and redirects to the login screen.
    """
    logout(request)
    return redirect('login')

def alert(request, pk):
    """
    Public view for a specific detection event.
    Accessed via the unique UUID link sent in alert notifications.
    """
    # Locate the specific alert record using the image filename (scrambled UUID)
    uploadAlert = UploadAlert.objects.filter(image=str(pk) + ".jpg")
    
    # Prepare the filter and queryset for display in the template
    myFilter = DetectionFilter(request.GET, queryset=uploadAlert)
    uploadAlert = myFilter.qs
    
    context = {'myFilter': myFilter, 'uploadAlert': uploadAlert}
    return render(request, 'detection/alert.html', context)