from django.shortcuts import render
from .models import * 
from django.contrib.auth.models import User
from rest_framework import generics,status
from rest_framework.decorators import APIView
from .serializer import *
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser,IsAuthenticated

class CategoryCreateListView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated,IsAdminUser]

class CategoryUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]
    
class EventCreateList(generics.ListCreateAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [IsAuthenticated]
    
    
class EventUpdataDelete(generics.RetrieveUpdateDestroyAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [IsAuthenticated]



class BookCreateList(APIView):
    def post(self,request):
        serializers = BookingSerializer(data=request.data)
        if serializers.is_valid():
            serializers.save()
            return Response(serializers.data, status=status.HTTP_200_OK)
        return Response(serializers.errors ,status=status.HTTP_200_OK)
    
    def get(self,request):
        book = Booking.objects.all()
        serializers = BookingSerializer(book,many=True)
        return Response(serializers.data,status=status.HTTP_200_OK)
    
    def put(self,request,pk):
        
        