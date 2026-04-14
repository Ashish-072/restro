from django.urls import path
from .views import *

urlpatterns = [
    path('',index,name='index'),
    path('about/',about,name='about'),
    path('gallery/',gallery,name='gallery'),
    path('contact/',contact,name='contact'),
    path('login/',login_view,name='login'),
    path('register/',register,name='register'),
    path('tables/',tables,name='tables'),
    path("menu",menu,name='menu'),
    
]