"""Seed the Django database with car makes and models.

Prefers server/database/data/car_records.json (shipped with the capstone);
falls back to a small embedded list when that file is unavailable.
Idempotent — safe to run repeatedly.
"""
import json
import os

from django.conf import settings

TYPE_MAP = {
    "sedan": "SEDAN",
    "suv": "SUV",
    "wagon": "WAGON",
    "hatchback": "HATCHBACK",
    "coupe": "COUPE",
    "convertible": "CONVERTIBLE",
    "minivan": "MINIVAN",
    "pickup": "PICKUP",
}

# (make, model, type) fallback used when car_records.json is missing.
FALLBACK_CARS = [
    ("Audi", "A4", "SEDAN"), ("Audi", "Q5", "SUV"),
    ("Kia", "Seltos", "SUV"), ("Kia", "Forte", "SEDAN"),
    ("Mercedes", "C-Class", "SEDAN"), ("Mercedes", "GLC", "SUV"),
    ("Nissan", "Altima", "SEDAN"), ("Nissan", "Rogue", "SUV"),
    ("Toyota", "Camry", "SEDAN"), ("Toyota", "RAV4", "SUV"),
]


def _load_records():
    path = os.path.join(settings.BASE_DIR, "database", "data",
                        "car_records.json")
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh).get("cars", [])
    except (OSError, ValueError):
        return []


def initiate():
    from .models import CarMake, CarModel

    grouped = {}
    for record in _load_records():
        make = record.get("make")
        model = record.get("model")
        if not make or not model:
            continue
        try:
            year = int(record.get("year") or 2021)
        except (TypeError, ValueError):
            year = 2021
        year = min(max(year, 2015), 2023)
        ctype = TYPE_MAP.get(str(record.get("bodyType", "")).lower(), "SEDAN")
        previous = grouped.get((make, model))
        if previous is None or year > previous[1]:
            grouped[(make, model)] = (ctype, year)

    if not grouped:
        grouped = {(m, n): (t, 2021) for m, n, t in FALLBACK_CARS}

    for (make_name, model_name), (ctype, year) in sorted(grouped.items()):
        car_make, _ = CarMake.objects.get_or_create(name=make_name)
        CarModel.objects.get_or_create(
            car_make=car_make, name=model_name,
            defaults={"type": ctype, "year": year},
        )

    _ensure_superuser()

    print(f"Populate: {CarMake.objects.count()} makes, "
          f"{CarModel.objects.count()} models.")


def _ensure_superuser():
    """Create the `root` admin user when missing (idempotent)."""
    from django.contrib.auth.models import User
    if not User.objects.filter(username="root").exists():
        User.objects.create_superuser(
            "root", "root@example.com",
            os.environ.get("DJANGO_SUPERUSER_PASSWORD", "RootPass123!"))
