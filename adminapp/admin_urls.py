from django.urls import path
from .views import *

urlpatterns = [
    path('admindash/',admindash,name='admindash'),
    path('manage_tables/',add_tables,name='manage_tables'),
    path('remove_table/<int:table_id>/',remove_table,name='remove_table'),
    path('add_food/',add_food,name='add_food'),
    path('order/',order,name='order'),
    path('booked_table/',booked_table,name='booked_table'),
 
]