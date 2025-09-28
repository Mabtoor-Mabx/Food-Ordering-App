from django.contrib import admin
from .models import Restaurant, FoodItem, CartItem, Order, OrderItem

admin.site.register(Restaurant)
admin.site.register(FoodItem)
admin.site.register(CartItem)
admin.site.register(Order)
admin.site.register(OrderItem)