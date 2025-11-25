from django.shortcuts import render,get_object_or_404,redirect
from .models import Event, Booking, Payment
from .form import BookingForm, PaymentForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.urls import reverse
from django.contrib.auth.models import User
from rest_framework.decorators import api_view
from .serializers import EventSerializer, BookingSerializer, PaymentSerializer
from rest_framework.response import Response



# Create your views here.
def home(request):
    return render(request, 'home.html')

def event_list(request):
    events = Event.objects.all()
    return render(request, 'event_list.html', {'events': events})

def event_detail(request, pk):
    event = get_object_or_404(Event, id=pk)
    return render(request, "event_detail.html", {"event": event})



@login_required
def book_event(request, pk):
    event = get_object_or_404(Event, id=pk)

    if request.method == "POST":
        seats = int(request.POST.get("seats_booked"))
        if seats > event.available_seats:
            return render(request, "book_event.html", {
                "event": event,
                "error": "Not enough seats available!"
            })

        # reduce seat count
        event.available_seats -= seats
        event.save()

        return redirect("event_detail", pk=event.id)

    return render(request, "book_event.html", {"event": event})




def user_login(request):
    if request.user.is_authenticated:
        # Already logged in, redirect accordingly
        if request.user.is_staff or request.user.is_superuser:
            return redirect(reverse('admin:index'))
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            # Admin/staff users -> admin panel
            if user.is_staff or user.is_superuser:
                return redirect(reverse('admin:index'))
            # Normal users -> home
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'login.html')



def register(request):
    """Simple user registration"""
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        user = User.objects.create_user(username=username, email=email, password=password1)
        user.save()
        messages.success(request, "Account created successfully! Please log in.")
        return redirect('login')

    return render(request, 'login.html')


# def select_fest(request):
#     return render(request, 'select_fest.html')

def select_fest(request):
    fest_event = Event.objects.filter(name__icontains="select fest").first()

    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user if request.user.is_authenticated else None
            booking.event = fest_event
            booking.save()
            fest_event.available_seats -= booking.seats_booked
            fest_event.save()
            return redirect('event_list')
    else:
        form = BookingForm()

    return render(request, "select_fest.html", {"event": fest_event, "form": form})

def payment_page(request):
    if request.method == 'POST':
        messages.success(request, "Payment processed successfully!")
        return redirect('event_list')  # redirect to your event page
    return render(request, 'payment.html')

def payment_success(request):
    return render(request, 'payment_success.html')


def booking_success(request):
    return render(request, 'booking_success.html')

def logout_view(request):
    """Logs the user out and shows a confirmation page."""
    logout(request)
    return render(request, 'logout.html')


def search_events(request):
    query = request.GET.get('q', '')  # get search text

    results = Event.objects.filter(
        name__icontains=query
    ) | Event.objects.filter(
        venue__icontains=query
    ) | Event.objects.filter(
        description__icontains=query
    )

    return render(request, 'search_results.html', {
        'query': query,
        'results': results
    })


@api_view(['GET'])
def get_events(request):
    events = Event.objects.all()
    serializer = EventSerializer(events, many=True)
    return Response(serializer.data)  


@api_view(['GET'])
def get_event(request, pk):
    try:
        event = Event.objects.get(id=pk)
    except Event.DoesNotExist:
        return Response({"error": "Event not found"}, status=status.HTTP_404_NOT_FOUND)

    serializer = EventSerializer(event)
    return Response(serializer.data)


@api_view(['PUT'])
def update_event(request, pk):
    try:
        event = Event.objects.get(id=pk)
    except Event.DoesNotExist:
        return Response({"error": "Event not found"}, status=404)

    serializer = EventSerializer(event, data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors, status=400)



@api_view(['PATCH'])
def partial_update_event(request, pk):
    try:
        event = Event.objects.get(id=pk)
    except Event.DoesNotExist:
        return Response({"error": "Event not found"}, status=404)

    serializer = EventSerializer(event, data=request.data, partial=True)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors, status=400)
