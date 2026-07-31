from django.contrib import admin
from .models import Weather, FavouriteCity


@admin.register(Weather)
class WeatherAdmin(admin.ModelAdmin):

    list_display = (
        "city",
        "country",
        "temperature",
        "condition",
        "humidity",
        "wind_speed",
        "pressure",
        "user",
        "created_at",
    )

    list_filter = (
        "country",
        "condition",
        "created_at",
    )

    search_fields = (
        "city",
        "country",
        "user__username",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    ordering = (
        "-created_at",
    )


@admin.register(FavouriteCity)
class FavouriteCityAdmin(admin.ModelAdmin):

    list_display = (
        "city",
        "country",
        "user",
        "created_at",
    )

    list_filter = (
        "country",
    )

    search_fields = (
        "city",
        "country",
        "user__username",
    )

    ordering = (
        "city",
    )