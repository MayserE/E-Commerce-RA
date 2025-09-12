import uuid

from django.db import models

from roles.models import Role


class UserStatus(models.TextChoices):
    ACTIVE = 'ACTIVE'
    INACTIVE = 'INACTIVE'


class User(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    email = models.EmailField(unique=True)
    password = models.TextField()
    status = models.CharField(max_length=128, choices=UserStatus.choices)
    name = models.CharField(max_length=128)
    last_name = models.CharField(max_length=128)
    birthday = models.DateField()
    phone_number = models.CharField(max_length=32)