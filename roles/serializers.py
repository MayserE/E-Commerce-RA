from rest_framework import serializers

from roles.models import Permission, Role, RolePermission


class PermissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Permission
        fields = ["id", "code", "description"]


class RoleSerializer(serializers.ModelSerializer):
    permissions = PermissionSerializer(many=True, read_only=True)

    class Meta:
        model = Role
        fields = ["id", "name", "status", "permissions"]


class RoleCreateSerializer(serializers.ModelSerializer):
    permission_codes = serializers.ListField(
        child=serializers.CharField(),
        write_only=True,
        required=True,
        allow_empty=False
    )

    class Meta:
        model = Role
        fields = ["id", "name", "status", "permission_codes"]

    def validate_name(self, value):
        value_upper = value.upper()
        if Role.objects.filter(name=value_upper).exists():
            raise serializers.ValidationError(
                f"Ya existe un rol con el nombre: {value_upper}"
            )
        return value_upper

    def validate_permission_codes(self, value):
        # eliminar duplicados
        unique_codes = list(dict.fromkeys([v.upper() for v in value]))

        # buscar permisos existentes en la BD
        existentes = set(
            Permission.objects.filter(code__in=unique_codes).values_list("code", flat=True)
        )
        faltantes = [v for v in unique_codes if v not in existentes]
        if faltantes:
            raise serializers.ValidationError(
                f"No existen permisos con los códigos: {', '.join(faltantes)}"
            )
        return unique_codes

    def create(self, validated_data):
        permission_codes = validated_data.pop("permission_codes", [])
        role_name = validated_data.pop("name").upper()

        role = Role.objects.create(name=role_name, **validated_data)

        role_permissions = []
        for code in permission_codes:
            permission = Permission.objects.get(code=code)
            role_permissions.append(RolePermission(role=role, permission=permission))

        RolePermission.objects.bulk_create(role_permissions)
        return role
