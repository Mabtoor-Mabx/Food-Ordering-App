from django.urls import path
from . import views

urlpatterns = [
    path("", views.restaurant_list, name="restaurant_list"),
    path("restaurant/<int:pk>/", views.restaurant_detail, name="restaurant_detail"),
    path("add-to-cart/<int:food_id>/", views.add_to_cart, name="add_to_cart"),
    path("remove-from-cart/<int:item_id>/", views.remove_from_cart, name="remove_from_cart"),
    path("cart/", views.cart_view, name="cart"),
    path("checkout/", views.checkout, name="checkout"),
    path("orders/", views.order_history, name="order_history"),
]
