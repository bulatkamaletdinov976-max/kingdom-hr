from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import User, Kingdom


class RegisterForm(forms.ModelForm):
    password = forms.CharField(label="Пароль", widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ["username", "password", "role", "kingdom", "age", "pigeon_email"]
        labels = {
            "username": "Логин", "role": "Роль", "kingdom": "Королевство",
            "age": "Возраст", "pigeon_email": "Голубь (email)"
        }

    def clean(self):
        data = super().clean()
        if data.get("role") == "subject" and not data.get("age"):
            self.add_error("age", "Укажите возраст подданного.")
        return data


class LoginForm(AuthenticationForm):
    username = forms.CharField(label="Логин")
    password = forms.CharField(label="Пароль", widget=forms.PasswordInput)


class AnswerForm(forms.Form):
    pass
