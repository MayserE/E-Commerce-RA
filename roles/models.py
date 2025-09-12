import uuid

from django.db import models


class PermissionCode(models.TextChoices):
    ROLE_VISUALIZATION = 'ROLE_VISUALIZATION'
    ROLE_REGISTRATION = 'ROLE_REGISTRATION'


class Permission(models.Model):
    class Meta:
        db_table = 'permissions'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.CharField(max_length=128, choices=PermissionCode.choices)
    description = models.CharField(max_length=128)


class RoleStatus(models.TextChoices):
    ACTIVE = 'ACTIVE'
    INACTIVE = 'INACTIVE'


class Role(models.Model):
    class Meta:
        db_table = 'roles'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    name = models.CharField(max_length=128)
    status = models.CharField(max_length=128, choices=RoleStatus.choices)