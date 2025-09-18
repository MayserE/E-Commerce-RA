from django.urls import path

from roles.views import RoleRegistrationView, PermissionListView, RoleListView, AddPermissionsToRoleView, \
    RemovePermissionsFromRoleView, UpdateRoleStatusView

urlpatterns = [
    path("register/", RoleRegistrationView.as_view(), name="role-register"),
    path("permissions/", PermissionListView.as_view(), name="permission-list"),
    path("roles/", RoleListView.as_view(), name="role-list"),
    path("roles/<uuid:role_id>/add-permissions/", AddPermissionsToRoleView.as_view(), name="add-permissions"),
    path("roles/<uuid:role_id>/remove-permissions/", RemovePermissionsFromRoleView.as_view(), name="remove-permissions"),
    path("roles/<uuid:pk>/update-status/", UpdateRoleStatusView.as_view(), name="update-role-status"),
]
