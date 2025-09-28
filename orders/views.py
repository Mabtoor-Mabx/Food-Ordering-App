from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, F


from .models import Restaurant, FoodItem, CartItem, Order, OrderItem, MenuItem

def food_detail(request, pk):
    food = get_object_or_404(MenuItem, pk=pk)
    return render(request, "orders/food_detail.html", {"food": food})

def restaurant_list(request):
    restaurants = Restaurant.objects.all()
    return render(request, "orders/restaurant_list.html", {"restaurants": restaurants})

def restaurant_detail(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk)
    menu_items = MenuItem.objects.filter(restaurant=restaurant)

    context = {
        "restaurant": restaurant,
        "menu_items": menu_items,
    }
    return render(request, "orders/restaurant_detail.html", context)

@login_required
def add_to_cart(request, food_id):
    food_item = get_object_or_404(MenuItem, id=food_id)

    # Check if this item is already in the cart
    cart_item, created = CartItem.objects.get_or_create(
        user=request.user,
        food_item=food_item,
    )

    if not created:
        # If already in cart, increase quantity
        cart_item.quantity += 1
        cart_item.save()

    return redirect("cart")  # redirect to cart page after adding

@login_required
def cart_view(request):
    cart_items = CartItem.objects.filter(user=request.user)
    total = 0
    for item in cart_items:
        # add a temporary attribute `subtotal` for each cart item
        item.subtotal = item.food_item.price * item.quantity
        total += item.subtotal

    return render(request, "orders/cart.html", {
        "cart_items": cart_items,
        "total": total,
    })


@login_required
def checkout(request):
    cart_items = CartItem.objects.filter(user=request.user)
    if not cart_items.exists():
        return render(request, "orders/checkout.html", {"order": None})

    total_price = sum(item.food_item.price * item.quantity for item in cart_items)

    order = Order.objects.create(
        user=request.user,
        restaurant=cart_items.first().food_item.restaurant,
        total_price=total_price,
    )

    for cart_item in cart_items:
        OrderItem.objects.create(
            order=order,
            food_item=cart_item.food_item,
            quantity=cart_item.quantity,
        )

    cart_items.delete()

    return render(request, "orders/checkout.html", {"order": order})



@login_required
def order_history(request):
    orders = Order.objects.filter(user = request.user).order_by("-created_at")
    return render(request, "orders/order_history.html", {"orders": orders})

@login_required
def remove_from_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, user=request.user)
    cart_item.delete()
    return redirect("cart")  # go back to cart after removing




















