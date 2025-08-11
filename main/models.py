from django.contrib.auth.models import User, AbstractUser
from django.db import models


# Create your models here.
class CustomUser(AbstractUser):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    image = models.ImageField(upload_to="images/team", null=True, blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.position})"
