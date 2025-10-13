from django.contrib.auth.models import User
from django.db import models
from django.db.models import CharField, TextField, IntegerField, ManyToManyField, ImageField


class Dish(models.Model):
    title = CharField(unique=True, max_length=100)
    description = TextField(unique=True, blank=True, default="Без описания")
    price = IntegerField()
    image = models.ImageField("Картинка", upload_to='static/main/media', blank=False, null=False)
    customers = ManyToManyField(User)

    def __str__(self):
        return self.title
