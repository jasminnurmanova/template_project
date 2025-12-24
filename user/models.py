from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    address=models.CharField(max_length=40,blank=True,null=True)
    image=models.ImageField(upload_to='users')
    contact=models.CharField(max_length=15)

    def __str__(self):
        return self.username

