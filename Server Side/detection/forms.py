from django.forms import ModelForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms

class CreateUserForm(UserCreationForm):
    """
    CreateUserForm extends the built-in Django UserCreationForm to include 
    email as a mandatory field and adds custom validation.
    """
    
    # Explicitly define the email field to make it required for the registration process
    email = forms.EmailField(required=True)

    class Meta:
        # Link this form to Django's default User model
        model = User
        
        # Specify the fields to be rendered in the HTML form
        # 'password1' and 'password2' are provided by UserCreationForm for confirmation
        fields = ['username', 'email', 'password1', 'password2']

    def clean_email(self):
        """
        Custom validation method to ensure that every registered user 
        has a unique email address in the database.
        """
        # Retrieve the email data from the form's cleaned_data dictionary
        email = self.cleaned_data.get('email')
        
        # Check the User database to see if this email is already registered
        if User.objects.filter(email=email).exists():
            # Raise a validation error if the email is not unique
            raise forms.ValidationError("This email is already in use.")
            
        # Return the validated email to be saved in the database
        return email