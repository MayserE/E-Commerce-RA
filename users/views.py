from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django.db.models import Q
from .models import User
from .serializers import (
    UserRegisterSerializer,
    UserCreateByAdminSerializer,
    UserUpdateSerializer,
    UserListSerializer, UserSerializer
)
from roles.models import Permission

# Registro público
class UserSelfRegisterView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = UserRegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response(UserRegisterSerializer(user).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Creación por admin
class UserCreateByAdminView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user  # ya no es AnonymousUser porque exigimos login

        # validar que su rol tenga el permiso USER_REGISTRATION
        has_permission = Permission.objects.filter(
            code="USER_REGISTRATION",
            rolepermission__role=user.role
        ).exists()

        if not has_permission:
            return Response(
                {"error": "No tienes permisos para crear usuarios."},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = UserCreateByAdminSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response(UserCreateByAdminSerializer(user).data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserSelfUpdateView(APIView):
    def put(self, request, pk):
        try:
            user = User.objects.get(pk=pk)
        except User.DoesNotExist:
            return Response({"error": "Usuario no encontrado"}, status=status.HTTP_404_NOT_FOUND)

        if request.user.id != user.id:
            return Response({"error": "No puede editar otro usuario."}, status=status.HTTP_403_FORBIDDEN)

        serializer = UserUpdateSerializer(user, data=request.data, partial=True)
        if serializer.is_valid():
            user = serializer.save()
            return Response(UserUpdateSerializer(user).data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Actualización por admin
class UserUpdateByAdminView(APIView):
    def put(self, request, pk):
        try:
            user = User.objects.get(pk=pk)
        except User.DoesNotExist:
            return Response({"error": "Usuario no encontrado"}, status=status.HTTP_404_NOT_FOUND)

        # Verificar permiso USER_UPDATED
        if not Permission.objects.filter(code="USER_UPDATED", rolepermission__role=request.user.role).exists():
            return Response({"error": "No tiene permiso para actualizar usuarios."}, status=status.HTTP_403_FORBIDDEN)

        serializer = UserUpdateSerializer(user, data=request.data, partial=True)
        if serializer.is_valid():
            user = serializer.save()
            return Response(UserUpdateSerializer(user).data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Listado de usuarios con filtros
class UserListView(APIView):
    def get(self, request):
        role = request.query_params.get("role")
        status_filter = request.query_params.get("status")
        search = request.query_params.get("search")

        queryset = User.objects.all()

        if role:
            queryset = queryset.filter(role__name__iexact=role.upper())
        if status_filter:
            queryset = queryset.filter(status__iexact=status_filter.upper())
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) |
                Q(last_name__icontains=search) |
                Q(email__icontains=search)
            )

        serializer = UserListSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class CurrentUserView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        serializer = UserSerializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)