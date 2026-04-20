from django.urls import path
from . import views

app_name = 'myApp'

urlpatterns = [
   path('', views.home_list, name='home_list'),
   path('menu/',views.menu_list, name='menu_list' ),
   path('stuff/', views.stuff_list, name='stuff_list'),
]

