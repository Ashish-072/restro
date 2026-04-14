from django.urls import path
from .views import *

urlpatterns = [
    path('userdash/',userdash,name='userdash'),
    path('book_table/',book_table,name='book_table'),
    path('track_table/',track_table,name='track_table'),
  
    
]