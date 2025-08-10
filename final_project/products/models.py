from django.db import models

# Create your models here.

class Product(models.Model):
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(max_length=255, blank=True, null=True)
    image = models.ImageField(upload_to='photos/%Y/%m/%d/')
    quantity = models.IntegerField(default=0)
    active = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        abstract = True
        ordering = ['-created']

    def __str__(self):
        return self.name


class Electronics(Product):
    pass

class Grocery(Product):
    pass

class Fashion(Product):
    pass

class Books(Product):
    pass

class Games(Product):
    pass

class Cars(Product):
    pass

class Computers(Product):
    pass
