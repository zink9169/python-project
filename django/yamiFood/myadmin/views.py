from django.shortcuts import render,redirect
from myApp.models import *
# Create your views here.


def imageslider_list(request):
    imageslider = Imageslider.objects.all().order_by('-id')

    return render(request, 'imageslider.html', {'imageslider': imageslider, })


def detail_imageslider(request, imageslider_id):
    imageslider = Imageslider.objects.filter(id = imageslider_id)
    return render(request, 'detail_imageslider.html', {'imageslider': imageslider, })

def dashboard(request):
    imageslider = Imageslider.objects.all().order_by('-id')

    return render(request, 'dashboard.html', {'imageslider': imageslider, })


def imageslider_create(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        image = request.FILES.get('image')
        imageslider = Imageslider(title=title, description= description, image= image)
        imageslider.save()
        return redirect("imageslider_list")
    return render(request, 'imageslider_form.html')


def delete_imageslider(request, imageslider_id):
    imageslider = Imageslider.objects.filter(id = imageslider_id)
    imageslider.delete()
    return redirect('imageslider_list')


def product_create(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        image = request.FILES.get('image')
        imageslider = Imageslider(title=title, description= description, image= image)
        imageslider.save()
        return redirect("imageslider_list")
    return render(request, 'imageslider_form.html')

def dashboard_view(request):
    imageslider_count = Imageslider.objects.count()
    return render(request, 'dashboard.html', {'imageslider_count' : imageslider_count,})