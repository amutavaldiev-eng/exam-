from django.shortcuts import render
from .models import * 
from django.contrib.auth.models import User
from rest_framework import generics,status
from rest_framework.decorators import APIView
from .serializer import *
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser,IsAuthenticated
from drf_spectacular.utils import extend_schema
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter,OrderingFilter
class CategoryCreateListView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAdminUser]

class CategoryUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAdminUser]
    

class EventCreateList(generics.ListCreateAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [SearchFilter,DjangoFilterBackend,OrderingFilter]
    search_fields = ['title','description']
    filterset_fields = ['category','location','start_time','ticket_price']
    ordering_fields = ['start_time','ticket_price']
    def perform_create(self,serializer):
        serializer.save(organizer=self.request.user)
    
class EventUpdataDelete(generics.RetrieveUpdateDestroyAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [IsAuthenticated]



class BookCreateList(APIView):
    permission_classes = [IsAuthenticated]
    @extend_schema(request=BookingSerializer, responses=BookingSerializer)  
    def post(self, request):
        serializer = BookingSerializer(data=request.data)
        if serializer.is_valid():
            event = serializer.validated_data['event']
            quantity = serializer.validated_data['quantity']
            if quantity > event.total_tiket:
                return Response({'error':'Not enough tickets'},status=status.HTTP_400_BAD_REQUEST)
            if not event.publication:
                return Response({'error':'Event is not published'},status=status.HTTP_400_BAD_REQUEST)
            serializer.save(user=request.user,total_price=event.ticket_price * quantity)
            event.total_tiket -= quantity
            event.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    
    permission_classes = [IsAuthenticated]
    def get(self, request):
        book = Booking.objects.all()
        serializer = BookingSerializer(book, many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)


class BookUpdateDelete(APIView):
    permission_classes = [IsAuthenticated]
    @extend_schema(request=BookingSerializer)  
    def put(self, request, pk):
        book = Booking.objects.filter(id=pk,user=request.user).first()
        if book is None:
            return Response({'error':'Booking not found'},status=status.HTTP_404_NOT_FOUND)
        serializer = BookingSerializer(book,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUES)
    
    def delete(self, request, pk):
        book = Booking.objects.filter(id=pk,user=request.user).first()
        if book is None:
            return Response({'error':'Booking not found'},status=status.HTTP_404_NOT_FOUND)
        if book.status == 'cancelled':
            return Response({'error':'Booking alredy canceled'},status=status.HTTP_400_BAD_REQUEST)
        event = book.event
        event.total_tiket += book.quantity
        event.save(update_fields=['total_tiket'])
        book.status = 'cancelled'
        book.save()
        return Response({'message':'Booking cancelled success'},status=status.HTTP_200_OK)