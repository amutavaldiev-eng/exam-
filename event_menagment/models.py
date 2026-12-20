from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name


class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.ForeignKey(Category,on_delete=models.CASCADE)
    location = models.CharField(max_length=255)
    start_time = models.TimeField(auto_now_add=True)
    end_time = models.TimeField()
    ticket_price = models.DecimalField(max_digits=10,decimal_places=2)
    total_tiket = models.PositiveIntegerField()
    organizer = models.ForeignKey(User,on_delete=models.CASCADE)
    publication = models.BooleanField(default=False)
    
    def __str__(self):
        return self.title


STATUS_CHOICES = (
        ('confirmed','Confirmed'),
        ('cancelled','Cancelled'),
    )
class Booking(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    event = models.ForeignKey(Event,on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    total_price = models.DecimalField(max_digits=10,decimal_places=2)
    booking_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default='confirmed')

    def __str__(self):
        return self.event


