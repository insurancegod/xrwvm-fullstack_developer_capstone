from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator


class CarMake(models.Model):
    """A car manufacturer, e.g. Audi or Toyota."""

    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, default="")

    def __str__(self):
        return self.name


CAR_TYPES = [
    ("SEDAN", "Sedan"),
    ("SUV", "SUV"),
    ("WAGON", "Wagon"),
    ("HATCHBACK", "Hatchback"),
    ("COUPE", "Coupe"),
    ("CONVERTIBLE", "Convertible"),
    ("MINIVAN", "Minivan"),
    ("PICKUP", "Pickup"),
]


class CarModel(models.Model):
    """A model offered by a car make, e.g. Audi A6 (Sedan)."""

    car_make = models.ForeignKey(
        CarMake, on_delete=models.CASCADE, related_name="car_models"
    )
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=20, choices=CAR_TYPES, default="SEDAN")
    year = models.IntegerField(
        validators=[MinValueValidator(2015), MaxValueValidator(2023)],
        default=2021,
    )

    def __str__(self):
        return f"{self.car_make.name} {self.name}"
