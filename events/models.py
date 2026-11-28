from django.db import models

# Create your models here.
class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateTimeField()
    location = models.CharField(max_length=200)
    total_seats = models.PositiveIntegerField()

    def __str__(self):
        return self.title

class Registration(models.Model):
    event = models.ForeignKey(
    Event,
    on_delete=models.CASCADE,
    related_name="registrations"
    )
    name = models.CharField(max_length=200)
    email = models.EmailField()
    registered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
         return f"{self.name} - {self.event.title}"