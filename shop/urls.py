from django.urls import path

from .views import (
    add_to_cart,
    cart,
    checkout,
    home,
    magazin,
    product_detail,
    remove_cart_item,
    sell,
)

urlpatterns = [
    path('', home, name='home'),
    path('magazin/', magazin, name='magazin'),
    path('product/<slug:slug>/', product_detail, name='product-detail'),
    path('cart/', cart, name='cart'),
    path('cart/add/<slug:slug>/', add_to_cart, name='add-to-cart'),
    path('cart/remove/<int:item_id>/', remove_cart_item, name='remove-cart-item'),
    path('checkout/', checkout, name='checkout'),
    path('sell/', sell, name='sell'),
    path('sell/<slug:slug>/', sell, name='sell-product'),
]
