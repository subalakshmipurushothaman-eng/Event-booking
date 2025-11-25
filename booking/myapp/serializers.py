from django import forms
from rest_framework import serializers
from.models import Event, Booking, Payment



class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = '__all__'

class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ['seats_booked']


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = ['name_on_card', 'card_number', 'expiry_date', 'cvv']
        widgets = {
            'expiry_date': forms.TextInput(attrs={'placeholder': 'MM/YYYY'}),
        }

