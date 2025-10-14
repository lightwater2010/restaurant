from crypt import methods
from urllib.response import addinfo

from django.contrib.auth import login, logout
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
    added_dishes = Dish.objects.filter(customers=user)

    cart_summ = sum([dish.price for dish in added_dishes])

    if request.method == "POST":
        id = request.POST.get("dish_id")
        action = request.POST.get("action")

        dish = Dish.objects.get(pk=id)

        if action == "add":
            dish.customers.add(user)
        elif action == "delete":
            dish.customers.remove(user)

        return redirect('home')

    return render(request, "main/home.html", {"user": user, "dishes": dishes, "added_dishes": added_dishes, "cart_summ": cart_summ})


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



@login_required
def cart_view(request):
    user = request.user

    dishes = Dish.objects.all()
    return_dishes = []

    for dish in dishes:
        if user in dish.customers.all():
            return_dishes.append(dish)

    cart_summ = sum([dish.price for dish in return_dishes])

    if request.method == "POST":
        id = request.POST.get("dish_id")
        dish = Dish.objects.get(pk=id)
        dish.customers.remove(user)

        return redirect("cart")

    return render(request, "main/cart.html", {"dishes": return_dishes, "cart_summ": cart_summ})

@login_required
def profile_view(request):
    user = request.user

    dishes = Dish.objects.all()
    return_dishes = []

    for dish in dishes:
        if user in dish.customers.all():
            return_dishes.append(dish)

    cart_summ = sum([dish.price for dish in return_dishes])

    return render(request, "main/profile.html", {"user": user, "cart_summ": cart_summ})


def logout_handler(request):
    logout(request)
    return redirect("login")

