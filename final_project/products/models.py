from django.db import models
from datetime import datetime

# Create your models here.

class Electronics(models.Model):
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(max_length=255, blank=True, null=True)
    image = models.ImageField(upload_to='photos/%Y/%m/%d/')
    quantity = models.IntegerField(default=0)
    active = models.BooleanField(default=True)
    created = models.DateTimeField(default=datetime.now)

    def __str__(self):
        return self.name


class Grocery(models.Model):
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(max_length=255, blank=True, null=True)
    image = models.ImageField(upload_to='photos/%Y/%m/%d/')
    quantity = models.IntegerField(default=0)
    active = models.BooleanField(default=True)
    created = models.DateTimeField(default=datetime.now)


    def __str__(self):
        return self.name


class Fashion(models.Model):
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(max_length=255, blank=True, null=True)
    image = models.ImageField(upload_to='photos/%Y/%m/%d/')
    quantity = models.IntegerField(default=0)
    active = models.BooleanField(default=True)
    created = models.DateTimeField(default=datetime.now)

    def __str__(self):
        return self.name
    

class Books(models.Model):
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(max_length=255, blank=True, null=True)
    image = models.ImageField(upload_to='photos/%Y/%m/%d/')
    quantity = models.IntegerField(default=0)
    active = models.BooleanField(default=True)
    created = models.DateTimeField(default=datetime.now)

    def __str__(self):
        return self.name
    

class Games(models.Model):
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(max_length=255, blank=True, null=True)
    image = models.ImageField(upload_to='photos/%Y/%m/%d/')
    quantity = models.IntegerField(default=0)
    active = models.BooleanField(default=True)
    created = models.DateTimeField(default=datetime.now)

    def __str__(self):
        return self.name


class Cars(models.Model):
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(max_length=255, blank=True, null=True)
    image = models.ImageField(upload_to='photos/%Y/%m/%d/')
    quantity = models.IntegerField(default=0)
    active = models.BooleanField(default=True)
    created = models.DateTimeField(default=datetime.now)

    def __str__(self):
        return self.name
    

class Computers(models.Model):
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(max_length=255, blank=True, null=True)
    image = models.ImageField(upload_to='photos/%Y/%m/%d/')
    quantity = models.IntegerField(default=0)
    active = models.BooleanField(default=True)
    created = models.DateTimeField(default=datetime.now)

    def __str__(self):
        return self.name
