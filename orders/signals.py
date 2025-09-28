from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import OrderItem, Order


@receiver([post_save, post_delete], sender=OrderItem)

def recompute_order_total(sender, instance, **kwargs):
    order = instance.order
    total = sum(item.food_item.price * item.quantity for item in order.order_items.all())

    Order.objects.filter(pk=order.pk).update(total=total)


    
