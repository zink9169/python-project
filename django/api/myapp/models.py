from django.db import models
from django.conf import settings
# Create your models here.

class Categories(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='categories/')


class Colors(models.Model):
    name = models.CharField(max_length=50)
    colorcode = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)


class  Sizes(models.Model):
    name = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

class Price(models.Model):
    vale = models.CharField(max_length=10)
    created_at = models.DateTimeField(auto_now_add=True)

class Products(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/')
    category = models.ForeignKey(Categories, on_delete= models.CASCADE)
    color = models.ManyToManyField(Colors)
    size = models.ManyToManyField(Sizes)
    price = models.ManyToManyField(Price)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='product')

# Create size for the product



