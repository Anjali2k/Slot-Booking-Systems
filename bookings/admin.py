from django.contrib import admin
from .models import Slot
from datetime import datetime, timedelta, time
from django.utils import timezone


class SlotAdmin(admin.ModelAdmin):
    list_display = ('slot_time', 'is_booked', 'booked_by')
    list_filter = ('is_booked',)
    search_fields = ('booked_by',)
    ordering = ('slot_time',)
    actions = ['generate_today_slots', 'generate_week_slots', 'mark_as_available']

    def generate_today_slots(self, request, queryset):
        base_date = timezone.localdate()  # local date in Asia/Kolkata
        start_dt = timezone.make_aware(datetime.combine(base_date, time(9, 0)))
        end_dt = timezone.make_aware(datetime.combine(base_date, time(17, 0)))
        interval = timedelta(minutes=30)

        current = start_dt
        created_count = 0
        while current < end_dt:
            _, created = Slot.objects.get_or_create(slot_time=current)
            if created:
                created_count += 1
            current += interval

        self.message_user(request, f"{created_count} slots generated for today (9 AM–5 PM IST).")
    generate_today_slots.short_description = "Generate slots for today (9 AM–5 PM)"

    def generate_week_slots(self, request, queryset):
        base_date = timezone.localdate()
        for day_offset in range(7):  # next 7 days
            current_date = base_date + timedelta(days=day_offset)
            start_dt = timezone.make_aware(datetime.combine(current_date, time(9, 0)))
            end_dt = timezone.make_aware(datetime.combine(current_date, time(17, 0)))
            interval = timedelta(minutes=30)

            current = start_dt
            while current < end_dt:
                Slot.objects.get_or_create(slot_time=current)
                current += interval

        self.message_user(request, "Slots for the next 7 days generated successfully!")
    generate_week_slots.short_description = "Generate slots for the next 7 days"

    def mark_as_available(self, request, queryset):
        updated = queryset.update(is_booked=False, booked_by=None)
        self.message_user(request, f"{updated} slots reset to available.")
    mark_as_available.short_description = "Reset selected slots to available"

admin.site.register(Slot,SlotAdmin)