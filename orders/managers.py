from django.db import models
from django.db.models import Count

class RestaurantManager(models.Manager):
    def with_menu_count(self):
        return self.annotate(menu_count=Count("menu_items"))
    
    