from django.contrib import admin
from mainapp.models import *

# Register your models here.
admin.site.register(Table)
admin.site.register(Booking)
admin.site.register(LoginInfo)
admin.site.register(UserProfile)
admin.site.register(FoodItem)
admin.site.register(FoodVariant)  
admin.site.register(Order)
admin.site.register(OrderItem)