from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

"""
URL Configuration for the detection app interface.
This module defines the web routes for user authentication, password management, 
and the public-facing alert image viewer.
"""

urlpatterns = [
    # Core User Authentication Routes
    path('login/', views.LoginPage, name='login'),
    path('register/', views.registerPage, name='register'),
    path('logout/', views.logoutUser, name='logout'),
    
    # Home page displaying the dashboard of detection logs
    path('', views.home, name='home'),

    # Django Built-in Password Reset Workflow
    # 1. Page where user enters email to request reset
    path('reset_password/',
        auth_views.PasswordResetView.as_view(template_name="detection/password_reset.html"),
        name="reset_password"),
    
    # 2. Confirmation page showing that the reset email was sent
    path('reset_password_sent/',
        auth_views.PasswordResetDoneView.as_view(template_name="detection/password_reset_sent.html"),
        name="password_reset_done"),
    
    # 3. Secure link page sent via email to set the new password
    # uidb64: User ID encoded in base 64 | token: One-time security token
    path('reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(template_name="detection/password_reset_form.html"),    
        name="password_reset_confirm"),
    
    # 4. Final success page confirming the password has been updated
    path('reset_password_complete/',
        auth_views.PasswordResetCompleteView.as_view(template_name="detection/password_reset_done.html"),   
        name="password_reset_complete"),

    # Dynamic Route for individual detection alerts
    # <uuid:pk> ensures the URL matches the unique ID generated in models.py
    path('alert/<uuid:pk>/', views.alert, name='alert'),
]