from django.shortcuts import render, redirect
from .forms import CustomUserCreationForm
from django.contrib import messages

# Create your views here.

def home(request):

   return render(request, 'pages/home.html')

def about(request):
   return render(request, 'pages/about.html')

def login(request):
   
   return render(request, 'pages/login.html')

def signup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}!')
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'pages/signup.html', {'form': form})
   