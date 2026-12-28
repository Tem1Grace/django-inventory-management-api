from django.db import models
from django.contrib.auth.models import AbstractUser, UserManager

# Create your models here.
class UserRole(models.TextChoices):
    ADMIN = 'administrator', 'Administrator'
    STAFF = 'staff', 'Staff'
    CUSTOMER = 'customer', 'Customer'

class CustomUserManager(UserManager):
    def create_user(self, username, email=None, password=None, **extra_fields):
        extra_fields.setdefault('role', UserRole.CUSTOMER)
        return super().create_user(username, email, password, **extra_fields)

    def create_superuser(self, username, email=None, password=None, **extra_fields):
        extra_fields['role'] = UserRole.ADMIN

        return super().create_superuser(username, email, password, **extra_fields)

class User(AbstractUser):

    role = models.CharField(
        max_length=20,
        choices=UserRole.choices,
        default=UserRole.CUSTOMER
    )

    objects = CustomUserManager()

    def __str__(self):
        return self.username