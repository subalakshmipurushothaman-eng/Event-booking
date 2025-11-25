from django import forms
from .models import Event, Booking, Payment

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['name', 'description', 'date', 'time', 'location', 'available_seats', 'price']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.TimeInput(attrs={'type': 'time'}),
            'description': forms.Textarea(attrs={'rows':4}),
        }

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['seats_booked']

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['name_on_card', 'card_number', 'expiry_date', 'cvv']
        widgets = {
            'expiry_date': forms.TextInput(attrs={'placeholder': 'MM/YYYY'}),
        }


    
