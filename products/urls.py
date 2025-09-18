from django.urls import path

from products.views import CreateProductView

urlpatterns = [
    path('create_product/', CreateProductView.as_view(), name='product_creation'),

]