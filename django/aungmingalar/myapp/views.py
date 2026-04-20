from django.shortcuts import render
from .models import *
# Create your views here.
def product_list(request):
    products = Product.object.all()
    return render(request, 'product.html', {'products = products'})

def home(request): 
    titles = Title.object.all()
    products = Product.object.all()
    return render(request, 'homePage.html', {'titles = titles ', 'products = products' } )


def contact(request):
    contact = Contact.object.all()
    return render(request, 'contact.html', {'contact = contact'})

def product(request):
    products = Product.object.all()
    return render(request, 'product.html', {'products = products'} )