from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('available/', views.available_slots, name='available_slots'),
    path('book/<int:slot_id>/', views.book_slot, name='book_slot'),
    path('booked/<str:name>/', views.booked_slots_by_name, name='booked_slots_by_name'),
    

    
]