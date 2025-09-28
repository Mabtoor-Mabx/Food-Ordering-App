# 🍴 Food Ordering App

A Django-based web application that allows users to browse restaurants, view menus, add items to a cart, and place orders. The app demonstrates core e-commerce functionality with a focus on simplicity and clarity.

---

## 🚀 Features

* User authentication (signup, login, logout)
* Restaurant listing and detail pages
* Dynamic menu for each restaurant
* Add to Cart / Remove from Cart functionality
* Cart page with live quantity and price calculation
* Checkout page with order summary
* Order management in Django Admin
* Clean and modular Django project structure

---

## 🛠️ Tech Stack

* **Backend**: Django (Python)
* **Frontend**: HTML, CSS, Bootstrap (customizable)
* **Database**: SQLite (default, can switch to PostgreSQL/MySQL)
* **Other**: Django ORM, Django Templating Engine

---

## 📂 Project Structure

```
foodorder/
│
├── orders/               # Core app: restaurants, menu items, cart, orders
│   ├── models.py         # Database models
│   ├── views.py          # Business logic
│   ├── urls.py           # Routes
│   └── templates/orders/ # HTML templates (cart.html, checkout.html, etc.)
│
├── accounts/             # Custom user app (if implemented)
│
├── static/               # Static files (CSS, JS, images)
│
├── foodorder/            # Project settings and configuration
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
└── manage.py             # Django CLI entrypoint
```

---

## ⚙️ Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/Mabtoor-Mabx/food-ordering-app.git
   cd food-ordering-app
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate    # Mac/Linux
   venv\Scripts\activate       # Windows
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Apply migrations**

   ```bash
   python manage.py migrate
   ```

5. **Create a superuser** (for Django admin)

   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**

   ```bash
   python manage.py runserver
   ```

7. **Access the app**

   * App: `http://127.0.0.1:8000/`
   * Admin: `http://127.0.0.1:8000/admin/`

---

## 🧩 Core Models

* **Restaurant**: Represents a restaurant
* **MenuItem**: Food items linked to a restaurant
* **CartItem**: Temporary storage for items in a user’s cart
* **Order**: Finalized order containing items and total price

---

## 🖼️ Screens (Templates)

* **Home / Restaurant list** – shows available restaurants
* **Restaurant detail** – shows restaurant info and its menu
* **Cart page** – shows added items with quantities and prices
* **Checkout page** – final order summary
* **Admin panel** – manage restaurants, menu items, and orders

---

## 🔧 Future Improvements

* Add payment gateway integration (Stripe/PayPal)
* Add order status tracking (Pending, Confirmed, Delivered)
* Add user profile with order history
* Deploy on cloud (Heroku/Render)

---

## 🤝 Contributing

Contributions are welcome!

* Fork the repo
* Create a feature branch
* Submit a pull request

---
