from django.db import models
from django.contrib.auth.models import User


# Create your models here.

class Event(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    date = models.DateField()
    time = models.TimeField()
    location = models.CharField(max_length=200)
    available_seats = models.PositiveIntegerField()
    
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    event_date = models.DateField(default="2025-01-01")

    def __str__(self):
        return self.name


class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    booking_date = models.DateTimeField(auto_now_add=True)
    seats_booked = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.user.username} - {self.event.name}"
    


class Payment(models.Model):
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE)
    name_on_card = models.CharField(max_length=100)
    card_number = models.CharField(max_length=16)
    expiry_date = models.CharField(max_length=7)
    cvv = models.CharField(max_length=3)
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    paid_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment for {self.booking.event.name} - ₹{self.amount}"

