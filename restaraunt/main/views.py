from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import *


# Create your views here.

def registration(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)

            return redirect('home')
        else:
            return render(request, "main/registration.html", {"form": form})

    form = RegistrationForm()
    return render(request, "main/registration.html", {"form": form})


@login_required
def home(request):
    user = request.user
    return render(request, "main/home.html", {"user": user})


def login_view(request):
    if request.method == "POST":
        form = LoginForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
        else:
            print("Форма неверна")

    else:
        form = LoginForm(request)

    return render(request, "main/login.html", {"form": form})