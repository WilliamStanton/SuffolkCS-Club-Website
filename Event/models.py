import datetime

from autoslug import AutoSlugField
from django.contrib.auth.models import User
from django.db import models
from django.utils.timezone import now


# Create your models here.
class Event(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to="images/event", null=True, blank=True)
    hosts = models.CharField(max_length=100)
    slug = AutoSlugField(populate_from="title", unique=True)
    location = models.CharField(
        max_length=100, default="Riverhead Technology Building, Room 206"
    )
    date = models.DateTimeField()

    def upcoming(self) -> bool:
        return self.date >= now()

    def __str__(self):
        return self.title


class EventLink(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="links")
    title = models.CharField(max_length=20)
    url = models.URLField()

    def __str__(self):
        return self.title
