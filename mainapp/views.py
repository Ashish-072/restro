from django.shortcuts import render, redirect
from django.contrib import messages
from mainapp.models import *

# Create your views here.
def index(request):
    return render(request,'mainapp/index.html')
def about(request):
    return render(request,'mainapp/about.html')
def gallery(request):
    return render(request,'mainapp/gallery.html')
def contact(request):
    return render(request,'mainapp/contact.html')

#login view
def login_view(request):
    if request.method == "POST":
        un = request.POST.get('username')
        pwd = request.POST.get('password')
        try:
            user = LoginInfo.objects.get(username=un, password=pwd)
            if user .user_type == 'admin':
                request.session['adminid'] = user.username
                request.session.set_expiry(0)
                messages.success(request,"Welcome Admin !! You have successfully logged in.")
                return redirect('admindash')
            elif user.user_type == 'customer':
                request.session['userid'] = user.username
                request.session.set_expiry(0)
                messages.success(request,"Welcome !! You have successfully logged in.")
                return redirect('userdash')
        except LoginInfo.DoesNotExist:
            messages.error(request, "Invalid username or password")
            return redirect('login')
    return render(request, "mainapp/login.html")

# register view
def register(request):
        if request.method == "POST":
            first_name = request.POST.get('first_name')
            last_name = request.POST.get('last_name')
            email = request.POST.get('email')
            phone = request.POST.get('phone')
            password = request.POST.get('password')
    
            # Check if email already exists
            if UserProfile.objects.filter(email=email).exists():
                messages.error(request, "Email already registered")
                return redirect('register')
    
            # Create new user
            UserProfile.objects.create(
                first_name=first_name,
                last_name=last_name,
                email=email,
                phone=phone
            )
            LoginInfo.objects.create(
                username=email,
                password=password
            )
            messages.success(request, "Registration successful. Please log in.")
            return redirect('login')    

        return render(request,'mainapp/register.html')
def tables(request):
    tables = Table.objects.all()
    return render(request,'mainapp/tables.html',{'tables': tables})

def menu(request):
    foods = FoodItem.objects.all()
    context = { 'foods': foods,  }

    return render(request, "mainapp/menu.html",context)
