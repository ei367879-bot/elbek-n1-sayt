from django.urls import path

from .views import home, magazin, product_detail

urlpatterns = [
    path('', home, name='home'),
    path('magazin/', magazin, name='magazin'),
    path('product/<slug:slug>/', product_detail, name='product-detail'),
]
