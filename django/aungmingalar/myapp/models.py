from django.db import models
from django.conf import settings

# Create Type here.
class Type(models.Model):
    name = models.CharField(max_length=100)


# Create your Color here.
class Color(models.Model):
    name = models.CharField(max_length=50)
    colorcode = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)


# Create your Size here.
class Size(models.Model):
    height = models.CharField(max_length=50)
    width = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)


# Create your Price here.
class Price(models.Model):
    price_tag = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)


# Create your Product here.
class Product(models.Model):
    name = models.CharField(max_length=50)
    image = models.ImageField(upload_to='products/')    
    created_at = models.DateTimeField(auto_now_add=True)
    type = models.ForeignKey(type, on_delete= models.CASCADE)
    color = models.ManyToManyField(Color)
    size = models.ManyToManyField(Size)
    price = models.ManyToManyField(Price)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='product')


#For page title
class Title(models.Model):
    title_name = models.CharField(max_length=200)
    title_image = models.ImageField(upload_to='homepages/')
    create_at = models.DateTimeField(auto_now_add=True)

#For page Contact
class Contact(models.Model):
    address = models.CharField(max_length=100)
    phone = models.CharField(max_length=50)
    gmail = models.CharField(max_length=50)
    
#For paage Benefit
class Benefit(models.model):
    b_title = models.CharField(max_length=100)
    b_text = models.CharField(max_length=400)
    b_image = models.ImageField(upload_to=' benefits/')
    create_at = models.DateTimeField(auto_now_add=True)    
    
