import uuid

from django.db import models


class PermissionCode(models.TextChoices):
    ROLE_REGISTRATION = 'ROLE_REGISTRATION'
    ROLE_VISUALIZATION = 'ROLE_VISUALIZATION'


class Permission(models.Model):
    class Meta:
        db_table = 'permissions'
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.CharField(max_length=128, choices=PermissionCode.choices)
    description = models.CharField(max_length=128)

    def __str__(self):
        return self.code


class Role(models.Model):
    class Meta:
        db_table = 'roles'
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=128, unique=True)
    status = models.CharField(max_length=20)
    permissions = models.ManyToManyField(Permission, through="RolePermission")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.name


class RolePermission(models.Model):
    class Meta:
        db_table = 'role_permissions'
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("role", "permission")

    def __str__(self):
        return f"{self.role.name} -> {self.permission.code}"
