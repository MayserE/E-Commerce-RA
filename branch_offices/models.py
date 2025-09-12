import uuid

from django.db import models

from users.models import User


class BranchOfficeStatus(models.TextChoices):
    ACTIVE = 'ACTIVE'
    INACTIVE = 'INACTIVE'


class BranchOffice(models.Model):
    class Meta:
        db_table = 'branch_offices'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    name = models.CharField(max_length=128)
    city = models.CharField(max_length=128)
    location = models.TextField()
    status = models.CharField(max_length=32, choices=BranchOfficeStatus.choices)


class BranchOfficeUser(models.Model):
    class Meta:
        db_table = 'branch_offices_users'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    branch_office = models.ForeignKey(BranchOffice, on_delete=models.CASCADE)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    is_manager = models.BooleanField(default=False)
    status = models.CharField(max_length=32, choices=BranchOfficeStatus.choices)
