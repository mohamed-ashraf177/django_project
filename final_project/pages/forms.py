from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Signup

class SignupForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Signup
        fields = UserCreationForm.Meta.fields + ('email', 'first_name', 'last_name',)

class LoginForm(AuthenticationForm):
    # AuthenticationForm already handles username and password
    pass
