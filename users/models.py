import uuid

from django.db import models

from roles.models import Role


class UserStatus(models.TextChoices):
    ACTIVE = 'ACTIVE'
    INACTIVE = 'INACTIVE'


class User(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    email = models.EmailField(unique=True)
    password = models.TextField()
    status = models.CharField(max_length=128, choices=UserStatus.choices)
    name = models.CharField(max_length=128)
    last_name = models.CharField(max_length=128)
    birthdate = models.DateField()
    phone_number = models.CharField(max_length=32)

    @property
    def is_authenticated(self):
        return True

    @property
    def is_anonymous(self):
        return False