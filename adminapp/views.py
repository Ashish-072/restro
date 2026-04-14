from urllib import request

from django.shortcuts import render ,redirect
from mainapp.models import *
from django.contrib import messages


# Create your views here.
def admindash(request):
    return render(request,'admin/admindash.html')

# manage tables

def add_tables(request):
    if not 'adminid' in request.session:
        messages.error(request, "Login first")
        return redirect('login')

    if request.method == "POST":
        table_number = request.POST.get('table_number')
        capacity = request.POST.get('capacity')
        table_image = request.FILES.get('table_image')  # Get the uploaded image file

        Table.objects.create(
            table_number=table_number,
            capacity=capacity ,
            table_image=table_image  # Save the image file to the model
        )
        messages.success(request, "Table added successfully")
        return redirect('manage_tables')
    tables = Table.objects.all()
    return render(request,'admin/manage_tables.html',{'tables':tables})

# remobve table 
def remove_table(request,table_id):
    if not 'adminid' in request.session:
        messages.error(request, "Login first")
        return redirect('login')

    Table.objects.get(id=table_id).delete()
    messages.success(request, "Table removed successfully")
    return redirect('manage_tables')

# add food item
def add_food(request):
    if not 'adminid' in request.session:
        messages.error(request, "Login first")
        return redirect('login')
    if request.method == "POST":
        name = request.POST.get('name')
        description = request.POST.get('description')
        image = request.FILES.get('image')  # Get the uploaded image file
        # varient
        type = request.POST.get('type')
        price = request.POST.get('price')
        
        if FoodItem.objects.filter(name=name).exists() and FoodVariant.objects.filter(type=type).exists()     :
            messages.error(request, "Food item with this name already exists")
            return redirect('add_food')
        elif FoodItem.objects.filter(name=name).exists() and not FoodVariant.objects.filter(type=type).exists():
            FoodVariant.objects.create(
                food=FoodItem.objects.get(name=name),
                type=type,
                price=price
            )   
            messages.success(request, "Food item added successfully")
            return redirect('add_food')
        else:
                food = FoodItem.objects.create(
                name=name,
                description=description,
                image=image  # Save the image file to the model
                )
                FoodVariant.objects.create(
                    food=food,
                    type=type,
                    price=price
                )  
                messages.success(request, " Food item added successfully")
                return redirect('add_food')    
    return render(request,'admin/add_food.html')

#order 
def order(request):
    if not 'adminid' in request.session:
        messages.error(request, "Login first")
        return redirect('login')
    if request.method == "POST":
        table = request.POST.get('table_number')
        waiter_name = request.POST.get('waiter_name')
        item = request.POST.get('item')
        quantity = request.POST.get('quantity')
        type = request.POST.get('type')
        price = request.POST.get('price')
        table = Table.objects.get(table_number= table) 
        item = FoodItem.objects.get(name=item)
        food_variant = FoodVariant.objects.get(type=type, price =price )
        order = Order.objects.create(table = table , waiter_name = waiter_name )
        OrderItem.objects.create(order =order ,food_variant =food_variant , quantity = quantity )
        messages.success(request, "order done !! ")
        return redirect('order')
    return render(request, "admin/order.html")

# booked table
def booked_table(request):
    if not 'adminid' in request.session:
        messages.error(request, "Login first")
        return redirect('login')
    adminid = request.session['adminid']
    table = Booking.objects.all()
    context={
        'tables':table ,
        'adminid':adminid

    }
    return render(request, "admin/booked_table.html",context)