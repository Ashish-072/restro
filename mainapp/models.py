from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

# Create your models here.
# table details 
class Table(models.Model):
    table_number = models.IntegerField(unique=True)
    capacity = models.IntegerField()
    table_image = models.ImageField(upload_to='table_images/', null=True, blank=True)
    def __str__(self):
        return f"Table {self.table_number}"
    
   # user details
   #  
class UserProfile(models.Model):
   
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    phone = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    address = models.TextField(blank=True, null=True)
    profile_image = models.ImageField(upload_to='profiles/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

#booking details
class Booking(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='bookings',null=True)
    table = models.ForeignKey(Table, on_delete=models.CASCADE)
    date = models.DateField()
    reservation_start= models.TimeField( null=True , blank=True)
    reservation_end = models.TimeField( null=True , blank=True)
    people = models.IntegerField()
    source = models.CharField(max_length=10)  # online / offline

    def __str__(self):
        return f"{self.table} - {self.date} {self.reservation_start} to {self.reservation_end} for {self.people} people"  
#login details
class LoginInfo(models.Model):
    choices = (
        ('admin', 'Admin'),
        ('customer', 'Customer'),
     )
    user_type = models.CharField(max_length=10, choices=choices, default='customer')       
    username = models.CharField(max_length=150, unique=True)
    password = models.CharField(max_length=128)  # In production, use Django's built-in User model and password hashing

    def __str__(self):
        return self.username
    
# food item details

class FoodItem(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='food/', null=True, blank=True)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name
    
class FoodVariant(models.Model):
    food = models.ForeignKey(FoodItem, on_delete=models.CASCADE)
    type = models.CharField(max_length=10)  # full / half
    price = models.IntegerField()

    def __str__(self):
        return f"{self.food.name} ({self.type})"

# table orders details
class Order(models.Model):
    table = models.ForeignKey(Table, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    waiter_name = models.CharField(max_length=100) 
    is_active = models.BooleanField(default=True)  # 🔥 session running

    def __str__(self):
        return f"Table {self.table.table_number} - {self.created_at}"

# order details
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    food_variant = models.ForeignKey(FoodVariant, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.food_variant} x {self.quantity}"