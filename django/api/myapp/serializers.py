from rest_framework import serializers
from .models import *

class CategoriesSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Categories
        fields = '__all__'


class ProductSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Products
        fields = '__all__'


class ColorSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Colors
        fields = '__all__'



class SizeSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Sizes
        fields = '__all__'

class PriceSerializer(serializers.ModelSerializer):

    class Meta:
        model = Price
        fields = '__all__'