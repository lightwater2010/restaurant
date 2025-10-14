
from django.urls import path

from .views import *

urlpatterns = [
    path('registration/', registration, name="register"),
    path('home/', home, name="home"),
    path('login/', login_view, name="login"),
    path('add_dish/', add_dish_view, name="add_dish"),
    path('cart/', cart_view, name="cart"),
    path('profile/', profile_view, name="profile"),
    path('', logout_handler, name="logout"),
]