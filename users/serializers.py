from django.contrib.auth.hashers import make_password
from rest_framework import serializers

from roles.models import Role, Permission
from users.models import User


class UserRegisterSerializer(serializers.ModelSerializer):
    email = serializers.EmailField()

    class Meta:
        model = User
        fields = ["id", "created_at", "updated_at", "email", "password", "name", "last_name", "birthdate",
                  "phone_number"]

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Este email ya está registrado.")
        return value

    def create(self, validated_data):
        try:
            role = Role.objects.get(name="CLIENTE")
        except Role.DoesNotExist:
            raise serializers.ValidationError({"role": "El rol CLIENTE no existe, debe crearse primero."})

        validated_data["role"] = role
        validated_data["password"] = make_password(validated_data["password"])
        validated_data["status"] = "ACTIVE"
        return super().create(validated_data)


class PermissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Permission
        fields = ["id", "code", "description"]

class RoleDetailSerializer(serializers.ModelSerializer):
    permissions = PermissionSerializer(many=True, source="permissions.all")

    class Meta:
        model = Role
        fields = ["id", "name", "status", "permissions"]


class UserCreateByAdminSerializer(serializers.ModelSerializer):
    role = serializers.PrimaryKeyRelatedField(queryset=Role.objects.all())
    role_detail = RoleDetailSerializer(source="role", read_only=True)

    class Meta:
        model = User
        fields = [
            "id",
            "role",
            "role_detail",
            "email",
            "password",
            "status",
            "name",
            "last_name",
            "birthdate",
            "phone_number",
            "created_at",
            "updated_at",
        ]

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Este email ya está registrado.")
        return value

    def validate_role(self, value):
        if not Role.objects.filter(id=value.id).exists():
            raise serializers.ValidationError("El rol asignado no existe.")
        return value

    def create(self, validated_data):
        validated_data["password"] = make_password(validated_data["password"])
        validated_data["status"] = "ACTIVE"
        return super().create(validated_data)


class UserUpdateSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(required=False)

    class Meta:
        model = User
        fields = ["email", "name", "last_name", "birthdate", "phone_number", "status"]

    def validate_email(self, value):
        if User.objects.filter(email=value).exclude(id=self.instance.id).exists():
            raise serializers.ValidationError("Este email ya está registrado por otro usuario.")
        return value

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance


class UserListSerializer(serializers.ModelSerializer):
    role_name = serializers.CharField(source="role.name", read_only=True)

    class Meta:
        model = User
        fields = ["id", "email", "name", "last_name", "status", "role_name", "created_at", "updated_at"]


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "id",
            "email",
            "name",
            "last_name",
            "birthdate",
            "phone_number",
            "status",
            "role",
            "created_at",
            "updated_at",
        ]
        depth = 1