from django.contrib import admin
from .models import Electronics, Grocery, Fashion, Computers, Books, Games, Cars

# Register your models here.

admin.site.register(Electronics)
admin.site.register(Grocery)
admin.site.register(Computers)
admin.site.register(Fashion)
admin.site.register(Books)
admin.site.register(Games)
admin.site.register(Cars)
