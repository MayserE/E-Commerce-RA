from django.urls import path

from categories.views import CreateCategoryView

urlpatterns = [
    path('create_category/', CreateCategoryView.as_view(), name='category_creation'),
]