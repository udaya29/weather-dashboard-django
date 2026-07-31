from django import forms
from django.contrib.auth.models import User
from .models import Weather, FavouriteCity


class RegisterForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter Password"
            }
        )
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Confirm Password"
            }
        )
    )

    class Meta:
        model = User

        fields = [
            "first_name",
            "last_name",
            "username",
            "email",
            "password",
        ]

        widgets = {

            "first_name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "First Name"
                }
            ),

            "last_name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Last Name"
                }
            ),

            "username": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Username"
                }
            ),

            "email": forms.EmailInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Email"
                }
            ),
        }

    def clean(self):

        cleaned_data = super().clean()

        password = cleaned_data.get("password")
        confirm = cleaned_data.get("confirm_password")

        if password != confirm:
            raise forms.ValidationError(
                "Passwords do not match."
            )

        return cleaned_data


class LoginForm(forms.Form):

    username = forms.CharField(
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Username"
            }
        )
    )

    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Password"
            }
        )
    )


class WeatherSearchForm(forms.Form):

    city = forms.CharField(
        max_length=100,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter City Name"
            }
        )
    )


class WeatherEditForm(forms.ModelForm):

    class Meta:

        model = Weather

        exclude = (
            "user",
            "created_at",
            "updated_at",
        )

        widgets = {

            "city": forms.TextInput(attrs={"class": "form-control"}),

            "region": forms.TextInput(attrs={"class": "form-control"}),

            "country": forms.TextInput(attrs={"class": "form-control"}),

            "temperature": forms.NumberInput(attrs={"class": "form-control"}),

            "feels_like": forms.NumberInput(attrs={"class": "form-control"}),

            "condition": forms.TextInput(attrs={"class": "form-control"}),

            "humidity": forms.NumberInput(attrs={"class": "form-control"}),

            "wind_speed": forms.NumberInput(attrs={"class": "form-control"}),

            "pressure": forms.NumberInput(attrs={"class": "form-control"}),

            "cloud": forms.NumberInput(attrs={"class": "form-control"}),

            "visibility": forms.NumberInput(attrs={"class": "form-control"}),

            "uv": forms.NumberInput(attrs={"class": "form-control"}),

            "sunrise": forms.TextInput(attrs={"class": "form-control"}),

            "sunset": forms.TextInput(attrs={"class": "form-control"}),

            "local_time": forms.TextInput(attrs={"class": "form-control"}),

            "icon": forms.URLInput(attrs={"class": "form-control"}),
        }


class FavouriteCityForm(forms.ModelForm):

    class Meta:

        model = FavouriteCity

        fields = [
            "city",
            "country",
        ]

        widgets = {

            "city": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "country": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),
        }