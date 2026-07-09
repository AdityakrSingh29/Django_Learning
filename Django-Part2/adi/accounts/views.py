from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model

User = get_user_model()


def home(request):
    users = User.objects.all()
    return render(request, "accounts.html", {"users": users})


def create_user(request):

    # Create User
    # User.objects.create_user(
    #     username="ad",
    #     email="aditya@gmail.com",
    #     password="123456"
    # )

    # Update Username
    # user = User.objects.filter(username="ad").first()
    # if user:
    #     user.username = "Aditya"
    #     user.save()

    # Update Password
    user = User.objects.filter(username="adit").first()
    if user:
        user.set_password("123456")
        user.save()

    return redirect("home")

