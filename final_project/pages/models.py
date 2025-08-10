from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class Signup(AbstractUser):

    def __str__(self):
        return self.username
        
    