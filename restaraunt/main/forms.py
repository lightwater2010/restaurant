from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.forms import EmailField, CharField


class RegistrationForm(UserCreationForm):
    email = EmailField(required=True)

    class Meta:
        model = User
        fields = ('username', "email", "password1", "password2",)

    #Убираю вспомогательный текст у полей
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field_name in self.fields:
            self.fields[field_name].help_text = None


class LoginForm(AuthenticationForm):
    username = CharField(label="Логин", required=True)

    # Убираю вспомогательный текст у полей
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field_name in self.fields:
            self.fields[field_name].help_text = None