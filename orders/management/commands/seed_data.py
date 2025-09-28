from django.core.management.base import BaseCommand
from orders.models import CustomUser, Restaurant, FoodItem
import random


class Command(BaseCommand):
    help = "Seed database with demo restaurants and food items"

    def handle(self, *args, **options):
        # Clear old data
        Restaurant.objects.all().delete()
        FoodItem.objects.all().delete()

        # Create or get demo owner
        owner, created = CustomUser.objects.get_or_create(
            username="demo_owner",
            defaults={
                "email": "mabtoor111@gmail.com",
                "is_staff": True,
                "is_superuser": True,
            },
        )
        if created:
            owner.set_password("password123")
            owner.save()

        # Restaurant data (with details)
        restaurant_data = [
            {
                "name": "Pizza Palace",
                "address": "12 Main Street, Food City",
                "description": "Famous for authentic Italian pizzas baked in a traditional stone oven."
            },
            {
                "name": "Burger Hub",
                "address": "45 King Road, Food City",
                "description": "A hotspot for gourmet burgers with fresh ingredients and homemade sauces."
            },
            {
                "name": "Sushi World",
                "address": "78 Ocean Avenue, Food City",
                "description": "Serving fresh sushi and Japanese dishes prepared by expert chefs."
            },
            {
                "name": "Taco Town",
                "address": "101 Fiesta Street, Food City",
                "description": "Mexican street food at its best — tacos, burritos, and nachos full of flavor."
            },
            {
                "name": "Pasta Point",
                "address": "99 Roma Lane, Food City",
                "description": "Homemade pasta and rich sauces inspired by traditional Italian recipes."
            },
        ]

        # Food items pool
        food_items = [
            "Margherita Pizza",
            "Pepperoni Pizza",
            "Cheese Burger",
            "Veggie Burger",
            "California Roll",
            "Salmon Sushi",
            "Beef Taco",
            "Chicken Taco",
            "Spaghetti Carbonara",
            "Fettuccine Alfredo",
            "BBQ Chicken Pizza",
            "Mushroom Pizza",
            "Double Cheese Burger",
            "Fish Burger",
            "Dragon Roll",
            "Tuna Roll",
            "Shrimp Taco",
            "Veggie Taco",
            "Penne Arrabiata",
            "Lasagna",
        ]

        # Create restaurants and assign random food items
        for rest in restaurant_data:
            restaurant = Restaurant.objects.create(
                name=rest["name"],
                address=rest["address"],
                owner=owner,
                description=rest["description"],
            )

            selected_items = random.sample(food_items, 10)
            for item_name in selected_items:
                FoodItem.objects.create(
                    restaurant=restaurant,
                    name=item_name,
                    description=f"Delicious {item_name} from {rest['name']}, freshly prepared daily.",
                    price=random.randint(5, 20),
                )

        self.stdout.write(self.style.SUCCESS("✅ Successfully seeded demo restaurants with rich details and food items"))
