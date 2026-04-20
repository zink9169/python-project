from rest_framework.decorators import api_view, renderer_classes, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.renderers import JSONRenderer
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.db.models import Q
from ..models import Colors
from ..serializers import *
from django.http import JsonResponse


@api_view(['POST'])
@ renderer_classes([JSONRenderer])
@permission_classes([IsAuthenticated])
def colors_create(request):
    serializer = ColorSerializer(data= request.data, context = {'request' : request})
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)    


@api_view(['GET'])
@renderer_classes([JSONRenderer])
@permission_classes([AllowAny])
def colors_list(request):
    search_query = request.query_params.get('search', None)
    colors = Colors.objects.all().order_by('-id')

    if search_query: 
        colors = colors.filter(Q(name__icontains=search_query))  # Double underscores

    serializers = ColorSerializer(colors, many=True)
    return Response(serializers.data)



@api_view(['GET'])
@renderer_classes([JSONRenderer])
@permission_classes([IsAuthenticated])
def colors_detail(request, pk):
    color = get_object_or_404(Colors, pk=pk)
    serializer = ColorSerializer(color)
    return Response(serializer.data)