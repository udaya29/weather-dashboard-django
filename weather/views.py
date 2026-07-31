from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from django.db.models import Avg, Max, Min
from django.core.paginator import Paginator
from django.http import HttpResponse

from .models import Weather, FavouriteCity

import csv
import os
import requests

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")


# ===========================
# HOME
# ===========================

def home(request):
    return render(request, "home.html")


# ===========================
# REGISTER
# ===========================

def register(request):

    if request.method == "POST":

        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        username = request.POST.get("username")
        email = request.POST.get("email")

        password = request.POST.get("password")
        confirm = request.POST.get("confirm_password")

        if password != confirm:

            messages.error(
                request,
                "Passwords do not match."
            )

            return redirect("register")

        if User.objects.filter(username=username).exists():

            messages.error(
                request,
                "Username already exists."
            )

            return redirect("register")

        if User.objects.filter(email=email).exists():

            messages.error(
                request,
                "Email already registered."
            )

            return redirect("register")

        User.objects.create_user(

            first_name=first_name,
            last_name=last_name,
            username=username,
            email=email,
            password=password

        )

        messages.success(
            request,
            "Registration Successful."
        )

        return redirect("login")

    return render(request, "register.html")


# ===========================
# LOGIN
# ===========================

def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")

        password = request.POST.get("password")

        user = authenticate(

            username=username,

            password=password

        )

        if user is not None:

            login(request, user)

            return redirect("weather")

        messages.error(
            request,
            "Invalid Username or Password."
        )

    return render(request, "login.html")


# ===========================
# LOGOUT
# ===========================

@login_required
def logout_view(request):

    logout(request)

    messages.success(
        request,
        "Logged Out Successfully."
    )

    return redirect("login")
# ===========================
# WEATHER DASHBOARD
# ===========================

@login_required(login_url="login")
def weather(request):

    weather = None
    forecast = None
    error = None

    search = request.GET.get("search", "")

    weather_data = Weather.objects.filter(user=request.user)

    if search:
        weather_data = weather_data.filter(
            city__icontains=search
        )

    weather_data = weather_data.order_by("-created_at")

    paginator = Paginator(weather_data, 5)

    page = request.GET.get("page")

    page_obj = paginator.get_page(page)

    total_searches = weather_data.count()

    average_temp = weather_data.aggregate(
        Avg("temperature")
    )["temperature__avg"] or 0

    highest_temp = weather_data.aggregate(
        Max("temperature")
    )["temperature__max"] or 0

    lowest_temp = weather_data.aggregate(
        Min("temperature")
    )["temperature__min"] or 0

    favourites = FavouriteCity.objects.filter(
        user=request.user
    )

    if request.method == "POST":

        city = request.POST.get("city")

        url = (
            f"http://api.weatherapi.com/v1/forecast.json"
            f"?key={API_KEY}"
            f"&q={city}"
            f"&days=5"
            f"&aqi=yes"
            f"&alerts=yes"
        )

        try:

            response = requests.get(
                url,
                timeout=10
            )

            response.raise_for_status()

            weather = response.json()

            if "error" in weather:

                error = weather["error"]["message"]

            else:

                forecast = weather["forecast"]["forecastday"]
                Weather.objects.create(

                user=request.user,

                city=weather["location"]["name"],
    region=weather["location"]["region"],
    country=weather["location"]["country"],

    temperature=weather["current"]["temp_c"],
    feels_like=weather["current"]["feelslike_c"],
    condition=weather["current"]["condition"]["text"],
    humidity=weather["current"]["humidity"],
    wind_speed=weather["current"]["wind_kph"],
    pressure=weather["current"]["pressure_mb"],
    cloud=weather["current"]["cloud"],
    visibility=weather["current"]["vis_km"],
    uv=weather["current"]["uv"],
    icon=weather["current"]["condition"]["icon"],
    local_time=weather["location"]["localtime"],
    sunrise=forecast[0]["astro"]["sunrise"],
    sunset=forecast[0]["astro"]["sunset"],

)

                weather_data = Weather.objects.filter(
                    user=request.user
                ).order_by("-created_at")

                paginator = Paginator(
                    weather_data,
                    5
                )

                page_obj = paginator.get_page(1)

                total_searches = weather_data.count()

                average_temp = weather_data.aggregate(
                    Avg("temperature")
                )["temperature__avg"] or 0

                highest_temp = weather_data.aggregate(
                    Max("temperature")
                )["temperature__max"] or 0

                lowest_temp = weather_data.aggregate(
                    Min("temperature")
                )["temperature__min"] or 0

        except requests.exceptions.ConnectionError:

            error = "No Internet Connection."

        except requests.exceptions.Timeout:

            error = "Request Timed Out."

        except Exception as e:

            error = str(e)
    return render(
        request,
        "weather.html",
        {
            "weather": weather,
            "forecast": forecast,
            "error": error,
            "page_obj": page_obj,
            "weather_data": page_obj,
            "favourites": favourites,
            "total_searches": total_searches,
            "average_temp": average_temp,
            "highest_temp": highest_temp,
            "lowest_temp": lowest_temp,
            "search": search,
        },
    )


# ===========================
# EXPORT CSV
# ===========================

@login_required(login_url="login")
def export_csv(request):

    response = HttpResponse(content_type="text/csv")

    response["Content-Disposition"] = (
        'attachment; filename="weather_history.csv"'
    )

    writer = csv.writer(response)

    writer.writerow([
        "City",
        "Region",
        "Country",
        "Temperature",
        "Condition",
        "Humidity",
        "Wind Speed",
        "Pressure",
        "Visibility",
        "UV Index",
        "Date",
    ])

    weather_list = Weather.objects.filter(
        user=request.user
    )

    for item in weather_list:

        writer.writerow([
            item.city,
            item.region,
            item.country,
            item.temperature,
            item.condition,
            item.humidity,
            item.wind_speed,
            item.pressure,
            item.visibility,
            item.uv,
            item.created_at.strftime("%d-%m-%Y %H:%M"),
        ])

    return response


# ===========================
# ADD FAVOURITE
# ===========================

@login_required(login_url="login")
def add_favourite(request, city):

    weather = get_object_or_404(
        Weather,
        user=request.user,
        city=city
    )

    FavouriteCity.objects.get_or_create(
        user=request.user,
        city=weather.city,
        defaults={
            "country": weather.country
        }
    )

    return redirect("weather")


# ===========================
# REMOVE FAVOURITE
# ===========================

@login_required(login_url="login")
def remove_favourite(request, id):

    favourite = get_object_or_404(
        FavouriteCity,
        id=id,
        user=request.user
    )

    favourite.delete()

    return redirect("weather")


# ===========================
# EDIT WEATHER
# ===========================
@login_required
def edit_weather(request, weather_id):
    weather = get_object_or_404(
        Weather,
        id=weather_id,
        user=request.user
    )

    if request.method == "POST":
        weather.city = request.POST.get("city")
        weather.region = request.POST.get("region")
        weather.country = request.POST.get("country")
        weather.temperature = request.POST.get("temperature")
        weather.feels_like = request.POST.get("feels_like")
        weather.condition = request.POST.get("condition")
        weather.humidity = request.POST.get("humidity")
        weather.wind_speed = request.POST.get("wind_speed")
        weather.pressure = request.POST.get("pressure")
        weather.cloud = request.POST.get("cloud")
        weather.visibility = request.POST.get("visibility")
        weather.uv = request.POST.get("uv")

        weather.sunrise = request.POST.get("sunrise", weather.sunrise)
        weather.sunset = request.POST.get("sunset", weather.sunset)
        weather.local_time = request.POST.get("local_time", weather.local_time)

        icon = request.POST.get("icon")
        if icon:
            weather.icon = icon

        weather.save()

        return redirect("weather")

    return render(request, "edit_weather.html", {"weather": weather})
# DELETE WEATHER
# ===========================

@login_required(login_url="login")
def delete_weather(request, id):

    weather = get_object_or_404(
        Weather,
        id=id,
        user=request.user
    )

    weather.delete()

    messages.success(
        request,
        "Weather record deleted successfully."
    )

    return redirect("weather")