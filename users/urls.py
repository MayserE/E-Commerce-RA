from django.urls import path

from users.views import UserSelfRegisterView, UserCreateByAdminView, UserSelfUpdateView, UserUpdateByAdminView, \
    UserListView, CurrentUserView

urlpatterns = [
    path("register/", UserSelfRegisterView.as_view(), name="user-self-register"),
    path("create/", UserCreateByAdminView.as_view(), name="user-create-by-admin"),
    path("<uuid:pk>/update/", UserSelfUpdateView.as_view(), name="user-self-update"),
    path("<uuid:pk>/admin-update/", UserUpdateByAdminView.as_view(), name="user-update-by-admin"),
    path("list/", UserListView.as_view(), name="user-list"),
    path("me/", CurrentUserView.as_view(), name="current_user")
]