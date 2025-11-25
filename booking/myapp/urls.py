from django.urls import path
from.import views

urlpatterns = [
    path('n/',views.home,name='home'),
    path('events/', views.event_list, name='event_list'),
    path('events/<int:pk>/', views.event_detail, name='event_detail'),
    path('events/<int:pk>/book/', views.book_event, name='book_event'),
    path('login/', views.user_login, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('select/', views.select_fest,name='select_fest'),
    path('payment/', views.payment_page, name='payment'),
    path('payment_success/', views.payment_success, name='payment_success'),
    path('success/', views.booking_success, name='booking_success'),
    path('search/', views.search_events, name='search_events'),
    path('events/', views.get_events, name='get_events'),
    path('events/<int:pk>/', views.get_event, name='get_event'),
    path('events/<int:pk>/update/', views.update_event, name='update_event'),
    path('events/<int:pk>/patch/', views.partial_update_event, name='patch_event'),
]
