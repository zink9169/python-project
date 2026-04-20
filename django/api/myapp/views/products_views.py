from rest_framework.decorators import api_view, renderer_classes, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.renderers import JSONRenderer
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.db.models import Q
from ..models import Products
from ..serializers import *
from django.http import JsonResponse


@api_view(['GET'])
@renderer_classes([JSONRenderer])
@permission_classes([AllowAny])
def products_list(request):
    search_query = request.query_params.get('search', None)
    products = Products.objects.all().order_by('-id')
 
    if search_query: 
        products = products.filter(Q(name__icontains=search_query))  # Double underscores

    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)


@api_view(['POST'])
@renderer_classes([JSONRenderer])
@permission_classes([IsAuthenticated])
def products_create(request):
    serializer = ProductSerializer(data=request.data, context={'request': request})
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@renderer_classes([JSONRenderer])
@permission_classes([IsAuthenticated])
def products_detail(request, pk):
    products = get_object_or_404(Products, pk=pk)
    serializer = ProductSerializer(products)
    return Response(serializer.data)

@api_view(['PUT'])
@renderer_classes([JSONRenderer])
@permission_classes([IsAuthenticated])
def products_update(request, pk): 
    product = get_object_or_404(Products, pk=pk)
    serializer = ProductSerializer(product, data=request.data, context={'request': request})
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
@renderer_classes([JSONRenderer])
@permission_classes([IsAuthenticated])
def products_delete(request, pk): 
    product = get_object_or_404(Products, pk=pk)
    product.delete()
    return Response({"detail": "Category deleted successfully."}, status= status.HTTP_200_OK)
