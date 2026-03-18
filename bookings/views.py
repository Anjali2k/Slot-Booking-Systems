from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import Slot

def home(request):
    return render(request, 'home.html')

def available_slots(request):
    now = timezone.now()
    slots = Slot.objects.filter(is_booked=False, slot_time__gte=now).order_by('slot_time')
    return render(request, 'available.html', {'slots': slots})

def book_slot(request, slot_id):
    slot = get_object_or_404(Slot, id=slot_id)
    if request.method == 'POST':
        name = request.POST.get('name')   # user enters their name directly
        slot.is_booked = True
        slot.booked_by = name
        slot.save()
        return redirect('booked_slots_by_name', name=name)
    return render(request, 'book.html', {'slot': slot})

def booked_slots_by_name(request, name):
    slots = Slot.objects.filter(is_booked=True, booked_by=name).order_by('slot_time')
    return render(request, 'booked.html', {'slots': slots, 'name': name})









