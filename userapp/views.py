from django.shortcuts import render ,redirect
from django.contrib import messages
from  mainapp.models import *  

# Create your views here.
def userdash(request):
    if 'userid' not in request.session:
        messages.error(request, "Please sign in to book a table.")
        return redirect('login')
    return render(request,'user/userdash.html')
# book_table
def book_table(request):
    if 'userid' not in request.session:
        messages.error(request, "Please sign in to book a table.")
        return redirect('login')
    userid  = request.session['userid']
    user = UserProfile.objects.get(email=userid)
    tables = Table.objects.all()
    if request.method == 'POST':
        table_id = request.POST.get('table_id')
        if request.method == "POST":
            table_id = request.POST.get("table")
            date = request.POST.get("date")
            reservation_start = request.POST.get("reservation_start")
            reservation_end = request.POST.get("reservation_end")
            people = request.POST.get("people")

        # Get actual table object
        table = Table.objects.get(id=table_id)
            # Create a new booking
        if table.capacity < int(people):
                messages.error(request, "Selected table cannot accommodate the number of people.")
                return redirect('book_table')
        elif Booking.objects.filter(table=table, date=date, reservation_start=reservation_start, reservation_end=reservation_end).exists():
                messages.error(request, "Selected table is already booked for the chosen date and time.")
                return redirect('book_table')  
        Booking.objects.create(
            user = user,
            table=table,    
            date=date,
            reservation_start=reservation_start,
            reservation_end=reservation_end,
            people=people,
            source='online'
        )
        messages.success(request, "Table booked successfully!")
        return redirect('book_table')

    return render(request,'user/book_table.html' ,{'tables': tables})


    # track table

def track_table(request):
    if 'userid' not in request.session:
        messages.error(request, "Please sign in to book a table.")
        return redirect('login')
    userid  = request.session['userid']
    user = UserProfile.objects.get(email=userid) 
    booking = Booking.objects.filter(user=user)
    return render(request,"user/track_table.html" ,{'bookings': booking})