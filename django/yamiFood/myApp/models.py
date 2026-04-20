from django.db import models

# Create your models here.

class Imageslider(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='images/')
    description = models.TextField()

    def __str__(self):
        return self.title
    

    
class Startabout(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='images/')
    description = models.TextField()

    def __str__(self):
        return self.title
    
class Gallery(models.Model): 
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='gallery/')

    def __str__(self):
        return self.name
    
class CustomerReview(models.Model): 
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='gallery/')
    description = models.CharField(max_length=200)

    def __str__(self):
        return self.name
    
class Information(models.Model): 
    phone = models.CharField(max_length=200)
    email = models.EmailField(max_length=200)
    location = models.TextField(max_length=200)

    def __str__(self):
        return self.phone
    

class Categories(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self) -> str:
        return self.name
    

class Menu(models.Model):
    categories = models.ForeignKey(Categories, on_delete=models.SET_NULL, null= True)
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='Menu/')
    description = models.TextField(max_length=20)
    price = models.IntegerField(default=0)
    
    def __str__(self) -> str:
        return self.name
    

class Stuff(models.Model):
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='Stuff/')
    position = models.TextField(max_length=200)
    facebook = models.URLField(max_length=100)
    telegram = models.URLField(max_length=100)
    viber = models.URLField(max_length=100)

    def __str__(self):
        return self.name
