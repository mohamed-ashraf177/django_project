from django.shortcuts import render, redirect, HttpResponse
from .forms import SignupForm, LoginForm
from .models import Signup
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm


# Create your views here.

def home(request):
   username = request.user.username if request.user.is_authenticated else "Guest"
   return render(request, 'pages/home.html', {'username': username.capitalize()})

def about(request):
   return render(request, 'pages/about.html')

def sign_up(request):
   if request.method == 'POST':
      dataform = SignupForm(request.POST)
      if dataform.is_valid():
         user = dataform.save()
         login(request, user) # Log the user in automatically after signup
         return redirect('home')
      
   else:
      dataform = SignupForm()
   
   return render(request, 'registration/signup.html', {'signupform': dataform})

def log_in(request):
   if request.method == 'POST':
      # AuthenticationForm works best when passed the request object
      loginform = LoginForm(request, data=request.POST)
      if loginform.is_valid():
         # The form's is_valid() method has already authenticated the user
         user = loginform.get_user()
         login(request, user)
         return redirect('home')
   else:
      loginform = LoginForm()

   # Pass the form *instance* to the template, not the class
   return render(request, 'registration/login.html', {'loginform': loginform})



from django.contrib.auth import logout

def log_out(request):
   logout(request)
   return redirect('login')
   
   


   
