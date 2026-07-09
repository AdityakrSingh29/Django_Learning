from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.decorators import login_required
from .decorators import admin_required,teacher_required,student_required

# Create your views here.
def register(request):
    if request.method=="POST":
        username=request.POST.get("username")
        email=request.POST.get('email')
        password=request.POST.get("password")

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
    return render(request,"accounts/register.html")

def login_user(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            if user.groups.filter(name="Admin").exists():
                return redirect("admin_dashboard")
            
            elif user.groups.filter(name="Teacher").exists():
                return redirect("teacher_dashboard")
            
            elif user.groups.filter(name="Student").exists():
                return redirect("student_dashboard")
            
            return redirect("home")

    return render(request, "accounts/login.html")

@login_required
@admin_required
def admin_dashboard(request):
    return render(request, "accounts/admin_dashboard.html")


@login_required
@teacher_required
def teacher_dashboard(request):
    return render(request, "accounts/teacher_dashboard.html")


@login_required
@student_required
def student_dashboard(request):
    return render(request, "accounts/student_dashboard.html")

def logout_user(request):

    logout(request)

    return redirect("login")

@login_required
def home(request):
    return render(request, "accounts/home.html")