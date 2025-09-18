from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from roles.models import Permission, Role
from roles.serializers import RoleCreateSerializer, RoleSerializer, PermissionSerializer


class PermissionListView(APIView):
    def get(self, request):
        permissions = Permission.objects.all()
        serializer = PermissionSerializer(permissions, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class RoleListView(APIView):
    def get(self, request):
        roles = Role.objects.all().prefetch_related("permissions")
        serializer = RoleSerializer(roles, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class RoleRegistrationView(APIView):
    def post(self, request):
        serializer = RoleCreateSerializer(data=request.data)
        if serializer.is_valid():
            role = serializer.save()
            return Response(RoleSerializer(role).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AddPermissionsToRoleView(APIView):
    def put(self, request, role_id):
        role = get_object_or_404(Role, id=role_id)
        permission_codes = request.data.get("permission_codes", [])

        if not isinstance(permission_codes, list):
            return Response({"error": "permission_codes debe ser una lista."}, status=status.HTTP_400_BAD_REQUEST)

        added_permissions = []
        for code in set(permission_codes):  # set() evita duplicados en la request
            try:
                permission = Permission.objects.get(code=code)
                if not role.permissions.filter(id=permission.id).exists():
                    role.permissions.add(permission)
                    added_permissions.append(code)
            except Permission.DoesNotExist:
                return Response({"error": f"El permiso {code} no existe."}, status=status.HTTP_400_BAD_REQUEST)

        role.save()
        return Response({
            "message": "Permisos añadidos correctamente.",
            "added_permissions": added_permissions,
            "role": RoleSerializer(role).data
        }, status=status.HTTP_200_OK)


class RemovePermissionsFromRoleView(APIView):
    def put(self, request, role_id):
        role = get_object_or_404(Role, id=role_id)
        permission_codes = request.data.get("permission_codes", [])

        if not isinstance(permission_codes, list):
            return Response({"error": "permission_codes debe ser una lista."}, status=status.HTTP_400_BAD_REQUEST)

        removed_permissions = []
        for code in set(permission_codes):  # evita intentar quitar el mismo permiso varias veces
            try:
                permission = Permission.objects.get(code=code)
                if role.permissions.filter(id=permission.id).exists():
                    role.permissions.remove(permission)
                    removed_permissions.append(code)
            except Permission.DoesNotExist:
                return Response({"error": f"El permiso {code} no existe."}, status=status.HTTP_400_BAD_REQUEST)

        role.save()
        return Response({
            "message": "Permisos eliminados correctamente.",
            "removed_permissions": removed_permissions,
            "role": RoleSerializer(role).data
        }, status=status.HTTP_200_OK)


class UpdateRoleStatusView(APIView):
    def put(self, request, pk):
        try:
            role = Role.objects.get(pk=pk)
        except Role.DoesNotExist:
            return Response({"error": "Rol no encontrado"}, status=status.HTTP_404_NOT_FOUND)

        new_status = request.data.get("status")
        if new_status not in ["ACTIVE", "INACTIVE"]:
            return Response({"error": "Estado inválido, use 'ACTIVE' o 'INACTIVE'"}, status=status.HTTP_400_BAD_REQUEST)

        role.status = new_status
        role.save()

        return Response({
            "message": f"El estado del rol '{role.name}' fue actualizado a {role.status}",
            "id": str(role.id),
            "name": role.name,
            "status": role.status
        }, status=status.HTTP_200_OK)