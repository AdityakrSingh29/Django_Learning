from django.shortcuts import render,redirect
from .forms import RegisterForm
# Create your views here.
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model,authenticate,login,logout
from .forms import updateProfileForm

User = get_user_model()

def register(request):

    if request.method == "POST":

        form = RegisterForm(request.POST, request.FILES)

        if form.is_valid():

            user = form.save(commit=False)

            user.set_password(form.cleaned_data["password"])

            user.save()

            return redirect("register")

    else:

        form = RegisterForm()

    return render(
        request,
        "accounts/register.html",
        {"form": form}
    )


def login_user(request):
    if request.method=="POST":
        username=request.POST.get("username")
        password=request.POST.get("password")

        user=authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request,user)
            return redirect("home")
        else:
            return render(request,
                          "accounts/login.html",
                          {"error":"Invalid username or password"})
    return render(request,"accounts/login.html")


def logout_user(request):
    logout(request)
    return redirect("login")

@login_required
def home(request):
    return render(request, "accounts/home.html")


from django.contrib.auth.decorators import login_required

@login_required
def profile(request):

    if request.method == "POST":

        form = updateProfileForm(
            request.POST,
            request.FILES,
            instance=request.user
        )

        if form.is_valid():

            form.save()

            return redirect("profile")

    else:

        form = updateProfileForm(instance=request.user)

    return render(
        request,
        "accounts/profile.html",
        {
            "form": form
        }
    )