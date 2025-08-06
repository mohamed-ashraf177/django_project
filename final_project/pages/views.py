from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(request):
   x = {
      'name': 'john',
      'age': 20,
      'city': 'New York'
   }
   return render(request, 'pages/home.html', x)

def about(request):
   return render(request, 'pages/about.html')