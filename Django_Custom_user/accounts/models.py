from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class CustomUser(AbstractUser):
    phone_number=models.CharField(max_length=10)
    date_of_birth=models.DateField(null=True,blank=True)
    profile_picture=models.ImageField(
        upload_to="profile_picture/",
        null=True,
        blank=True
    )