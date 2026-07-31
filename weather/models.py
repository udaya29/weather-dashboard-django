# from django.db import models
# from django.contrib.auth.models import User


# class Weather(models.Model):

#     user = models.ForeignKey(
#         User,
#         on_delete=models.CASCADE
#     )


#     city = models.CharField(
#         max_length=100
#     )


#     region = models.CharField(
#         max_length=100
#     )


#     country = models.CharField(
#         max_length=100
#     )


#     temperature = models.FloatField()


#     condition = models.CharField(
#         max_length=100
#     )


#     humidity = models.IntegerField()


#     wind_speed = models.FloatField()


#     pressure = models.FloatField()


#     feels_like = models.FloatField()


#     cloud = models.IntegerField()


#     local_time = models.CharField(
#         max_length=100
#     )


#     created_at = models.DateTimeField(
#         auto_now_add=True
#     )


#     updated_at = models.DateTimeField(
#         auto_now=True
#     )



#     def __str__(self):

#         return self.city
from django.db import models
from django.contrib.auth.models import User


class Weather(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="weather_history"
    )

    city = models.CharField(max_length=100)
    region = models.CharField(max_length=100)
    country = models.CharField(max_length=100)

    temperature = models.FloatField()
    feels_like = models.FloatField(default=0)

    condition = models.CharField(max_length=100)

    humidity = models.IntegerField()
    wind_speed = models.FloatField()
    pressure = models.FloatField()

    cloud = models.IntegerField(default=0)

    visibility = models.FloatField(default=0)

    uv = models.FloatField(default=0)

    sunrise = models.CharField(
        max_length=50,
        blank=True,
        default=""
    )

    sunset = models.CharField(
        max_length=50,
        blank=True,
        default=""
    )

    local_time = models.CharField(
        max_length=100,
        blank=True,
        default=""
    )
    icon = models.CharField(
    max_length=255,
    blank=True,
    default=""
)
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )
    class Meta:
     ordering = ["-created_at"]

    def __str__(self):
        return f"{self.city} ({self.user.username})"


class FavouriteCity(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="favourites"
    )

    city = models.CharField(max_length=100)

    country = models.CharField(
        max_length=100,
        blank=True,
        default=""
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["city"]
        constraints = [
            models.UniqueConstraint(
                fields=["user", "city"],
                name="unique_favourite_city"
            )
        ]

    def __str__(self):
        return f"{self.city} - {self.user.username}"