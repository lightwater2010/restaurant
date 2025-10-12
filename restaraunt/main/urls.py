from django.urls import path

from .views import *

urlpatterns = [
    path('registration/', registration, name="register"),
    path('home/', home, name="home"),
    path('login/', login_view, name="login"),
]