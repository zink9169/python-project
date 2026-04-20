from django.urls import path
from . import views
urlpatterns = [
    path('imageslider/', views.imageslider_list, name='imageslider_list'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('imageslider_create/', views.imageslider_create, name='imageslider_create'),
    path('delete/<int:imageslider_id>/', views.delete_imageslider, name='delete_imageslider'),
    path('detail/<int:imageslider_id>/', views.detail_imageslider, name='detail_imageslider'),


]