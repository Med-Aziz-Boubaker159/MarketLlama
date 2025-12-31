from django.db import models
from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('customer', 'Customer'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)

    def __str__(self):
        attributes = vars(self)
        attributes_string = ', '.join([f"{key}: {value}" for key, value in attributes.items()])
        return f"CustomUser({attributes_string})"
