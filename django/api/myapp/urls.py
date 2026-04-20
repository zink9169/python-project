from django.urls import path
from .views import categories_views, products_views, colors_views , sizes_views

urlpatterns = [

    #categories
    path('categories/', categories_views.categories_list, name='categories'),  # List all categories
    path('categories/create/', categories_views.categories_create, name='categories_create'),  # Create a new category
    path('categories/<int:pk>/', categories_views.categories_detail, name='categories_detail'),  # Retrieve a single category by its ID
    path('categories/<int:pk>/update/', categories_views.categories_update, name='categories_update'),  # Update a specific category
    
    path('categories/<int:pk>/delete/', categories_views.categories_delete, name='categories_delete'),


    #product
    path('products/', products_views.products_list, name = 'products_list'),
    path('products/create/', products_views.products_create, name='products_create'),  # Create a new category
    
    path('products/<int:pk>/', products_views.products_detail, name='products_detail'),  # Retrieve a single category by its ID
    path('products/<int:pk>/update/', products_views.products_update, name='products_update'),  # Update a specific category
    path('products/<int:pk>/delete/', products_views.products_delete, name='products_delete'),

    #colors
    path('colors/', colors_views.colors_list, name='colors_list'),
    path('colors/create/',colors_views.colors_create, name='colors_create'),
    path('colors/<int:pk>/', colors_views.colors_detail, name='colors_detail'),

    #size 
    path('size/', sizes_views.sizes_list, name='size_list'),
    path('sizes/detail/', sizes_views.sizes_detail , name= 'sizes_detail'),
]
