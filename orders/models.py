from django.db import models
from django.conf import settings
from accounts.models import CustomUser

User = settings.AUTH_USER_MODEL

class Restaurant(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=255, default="Unknown address") 
    description = models.TextField(blank=True)
    owner = models.ForeignKey(                  
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="restaurants",
        null=True,
        blank=True,
    )


    def __str__(self):
        return self.name
    
class FoodItem(models.Model):
    restaurant = models.ForeignKey(Restaurant, related_name = "food_items", on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=6, decimal_places=2)


    def __str__(self):
        return f"{self.name} ({self.restaurant.name})"
    
class MenuItem(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name="menu_items")
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return self.name


class CartItem(models.Model):
    user = models.ForeignKey(User, related_name="cart_items", on_delete=models.CASCADE)
    food_item = models.ForeignKey(FoodItem, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)


    def __str__(self):
        return f"{self.quantity} x {self.food_item.name} for {self.user.username}"
    
    @property

    def total_price(self):
        return self.food_item.price * self.quantity
    
class Order(models.Model):
    user = models.ForeignKey("accounts.CustomUser", on_delete=models.CASCADE)
    restaurant = models.ForeignKey("Restaurant", on_delete=models.CASCADE, null=True, blank=True)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)  # ✅ correct field
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} by {self.user.username}"

    def get_total(self):
        return sum(item.food_item.price * item.quantity for item in self.order_items.all())



class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="order_items")
    food_item = models.ForeignKey("FoodItem", on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.food_item.name}"

    

    @property
    def total_price(self):
        return self.food_item.price * self.quantity
    
    