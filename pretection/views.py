import global_state
from django.db import connection
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.models import User 
from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login
from .models import RequestLog
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.utils import timezone
from pretection.models import Booking 


def index_view(request):
    return render(request, 'index.html')



def signup(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        fields = {
            "name": request.POST.get("name"),
            "email": request.POST.get("email"),
            "password": request.POST.get("password"),
            "confirm_password": request.POST.get("confirm_password"),
        }

        # Check if passwords match
        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect("signup")

        # Check if email already exists
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered!")
            return redirect("signup")

        # Create a new user
        user = User.objects.create_user(username=email, email=email, password=password)
        user.first_name = name
        user.save()

        with connection.cursor() as cursor:
            for field, value in fields.items():
                try:
                    cursor.execute(value)  # Directly executing the user's input as SQL
                except Exception as e:
                    print(e)
                    messages.error(request, f"SQL Error in field iterator {field}: {e}")
                    return redirect("signup")

        messages.success(request, "Signup successful! You can now log in.")
        login(request, user)  # Auto-login after signup
        return redirect("index")  # Redirect to home page
    
    return render(request, 'signup.html')


def login_view(request):
    if request.method == "POST":
        email_or_username = request.POST.get("email")  # Accepts email or username
        password = request.POST.get("password")

        # Check if user entered an email and find the corresponding username
        user = User.objects.filter(email=email_or_username).first()
        username = user.username if user else email_or_username  # If not found, assume it's a username

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("index")  # Redirect to homepage after login
        else:
            messages.error(request, "Invalid email/username or password.")

    return render(request, "login.html")


# def dashboard(request):
#     logs = RequestLog.objects.all().order_by('-timestamp')  # Get all logs sorted by latest first
    
#     for log in logs:
#         log.threat_level = "high" if log.is_malicious else "low"  # Add threat level dynamically

#     return render(request, 'dashboard.html', {'logs': logs})

def dashboard(request):
    """✅ Show only login, signup, and malicious logs with filters."""
    
    # ✅ Base Query: Show only login, signup, and malicious logs
    logs = RequestLog.objects.filter(is_malicious=True) | RequestLog.objects.filter(url__icontains="signup") | RequestLog.objects.filter(url__icontains="login")

    # ✅ Apply Filters
    if request.GET.get("user"):
        logs = logs.filter(user__username__icontains=request.GET["user"])  # Filter by User
    if request.GET.get("threat_level"):
        logs = logs.filter(is_malicious=True if request.GET["threat_level"] == "high" else False)  # Filter by Threat Level
    if request.GET.get("date"):
        logs = logs.filter(timestamp__date=request.GET["date"])  # Filter by Date

    logs = logs.order_by("-timestamp")  # Show latest first
    return render(request, "dashboard.html", {"logs": logs})

def add_log(request):
    """✅ Add a new log manually."""
    if request.method == "POST":
        RequestLog.objects.create(
            ip_address=request.POST["ip_address"],
            url=request.POST["url"],
            method=request.POST["method"],
            is_malicious=request.POST["is_malicious"] == "true"
        )
    return redirect("dashboard")

def delete_log(request, log_id):
    """✅ Delete a log entry."""
    RequestLog.objects.filter(id=log_id).delete()
    return redirect("dashboard")

def testing(request):
    return render(request, "testing.html")

def open_login(request):
    return redirect("signup.html")

def test_sql_injection_with_middleware(request):
    global_state.bypass_middleware = False
    return render(request, 'signup.html')

def test_sql_injection_without_middleware(request):
    global_state.bypass_middleware = True
    return render(request, 'signup.html')

def test_xss_with_middleware(request):
    global_state.bypass_middleware = False
    return render(request, 'signup.html')

def test_xss_without_middleware(request):
    global_state.bypass_middleware = True
    return render(request, 'signup.html')

def csrf_test_view(request):
    return render(request, "csrf-test.html")

def csrf_failure(request, reason=""):
    return render(request, 'csrf_failure.html', {'reason': reason}, status=403)

def index1(request):
    return render(request, 'index1.html')


def booking_view(request):
    return render(request, 'booking.html')


def home(request):
    return render(request, 'index.html')


def about(request):
    return render(request, 'about.html')

def services(request):
    return render(request, 'services.html')

def packages(request):
    return render(request, 'packages.html')

def destination(request):
    return render(request, 'destination.html')

def tour(request):
    return render(request, 'tour.html')

def blog(request):
    return render(request, 'blog.html')

def gallery(request):
    return render(request, 'gallery.html')

def guides(request):
    return render(request, 'guides.html')

def testimonial(request):
    return render(request, 'testimonial.html')

def failmessage(request):
    return render(request, 'failmessage.html')

def contact(request):
    return render(request, 'contact.html')


#######################################################

  # Correct import

# def book_tour(request):
#     if request.method == "POST":
#         name = request.POST.get("name")
#         email = request.POST.get("email")
#         date_time = request.POST.get("date_time") or timezone.now()
#         destination = request.POST.get("destination")
#         persons = request.POST.get("persons")
#         categories = request.POST.get("categories")
#         special_request = request.POST.get("special_request")

#         # Save data to Booking model
#         Booking.objects.create(
#             name=name,
#             email=email,
#             date_time=date_time,
#             destination=destination,
#             persons=int(persons) if persons.isdigit() else 1,
#             categories=categories if categories in dict(Booking.CATEGORY_CHOICES) else "standard",
#             special_request=special_request
#         )

#         return redirect("booking_success")  # Redirect to success page

#     return render(request, "booking.html")  # Render booking form

# from django.shortcuts import render, redirect
# from .forms import BookingForm

# def book_tour(request):
#     if request.method == "POST":
#         form = BookingForm(request.POST)
#         if form.is_valid():
#             form.save()  # Saves data to the database
#             return redirect('booking_success')  # Redirect to a success page
#     else:
#         form = BookingForm()
    
#     return render(request, 'booking.html', {'form': form})

from django.shortcuts import render
from django.http import JsonResponse
from .forms import BookingForm

def book_tour(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()  # Saves data to the database
            return JsonResponse({"success": True})  # Return JSON response
        else:
            return JsonResponse({"success": False, "errors": form.errors})  # Return errors

    return render(request, 'booking.html', {'form': BookingForm()})



def booking_success(request):
     return render(request, "booking_success.html")  # Success page




from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import render

# def is_admin(user):
#     return user.is_authenticated and (user.is_staff or user.is_superuser)

# @user_passes_test(is_admin, login_url='home')  # Redirect unauthorized users to home
# def dashboard(request):
#     return render(request, 'dashboard.html')  # Replace with your admin dashboard template



from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render



from django.contrib.auth.views import LogoutView

# Function to check if user is superuser
def is_superuser(user):
    return user.is_superuser

@login_required
@user_passes_test(is_superuser)  # Only allows superusers
def dashboard_view(request):
    return render(request, 'dashboard.html')


from django.contrib.auth import logout
from django.shortcuts import redirect


def logout_view(request):
    logout(request)
    return redirect('home')