from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import *
from .models import Dish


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

    dishes = Dish.objects.all()

    if request.method == "POST":
        id = request.POST.get("dish_id")
        dish = Dish.objects.get(pk=id)
        dish.customers.add(user)
        dish.save()
        return render(request, "main/home.html", {"user": user, "dishes": dishes})

    return render(request, "main/home.html", {"user": user, "dishes": dishes})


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

@login_required
def add_dish_view(request):
    user = request.user
    if request.method == "POST":
        form = AddDishForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            form = AddDishForm()
            return render(request, "main/add_dish.html", {"form": form, "user": user})

    form = AddDishForm()
    return render(request, "main/add_dish.html", {"form": form, "user": user})




