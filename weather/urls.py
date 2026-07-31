from django.urls import path
from . import views

urlpatterns = [

    # Home
    path(
        "",
        views.home,
        name="home"
    ),

    # Authentication
    path(
        "register/",
        views.register,
        name="register"
    ),

    path(
        "login/",
        views.login_view,
        name="login"
    ),

    path(
        "logout/",
        views.logout_view,
        name="logout"
    ),

    # Weather Dashboard
    path(
        "weather/",
        views.weather,
        name="weather"
    ),

    # Edit Weather
    path(
    "weather/edit/<int:weather_id>/",
    views.edit_weather,
    name="edit_weather",
),

    # Delete Weather
    path(
        "weather/delete/<int:id>/",
        views.delete_weather,
        name="delete_weather"
    ),

    # Export CSV
    path(
        "weather/export/",
        views.export_csv,
        name="export_csv"
    ),

    # Favourite Cities
    path(
        "weather/favourite/add/<str:city>/",
        views.add_favourite,
        name="add_favourite"
    ),

    path(
        "weather/favourite/delete/<int:id>/",
        views.remove_favourite,
        name="remove_favourite"
    ),

]