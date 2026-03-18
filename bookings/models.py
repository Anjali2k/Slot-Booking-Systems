from django.db import models

# Create your models here.
class Slot(models.Model):
    slot_time = models.DateTimeField()
    is_booked = models.BooleanField(default=False)
    booked_by = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        status = "Booked" if self.is_booked else "Available"
        return f"{self.slot_time.strftime('%Y-%m-%d %H:%M')} - {status}"
