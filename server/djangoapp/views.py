from django.http import JsonResponse
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt

import json
import logging

from .models import CarModel
from .restapis import get_request, analyze_review_sentiments, post_review

# Get an instance of a logger
logger = logging.getLogger(__name__)


# Create your views here.

# `login_user` view to handle sign in request
@csrf_exempt
def login_user(request):
    # Get username and password from request.POST dictionary
    data = json.loads(request.body)
    username = data['userName']
    password = data['password']
    # Try to check if provide credential can be authenticated
    user = authenticate(username=username, password=password)
    data = {"userName": username}
    if user is not None:
        # If user is valid, call login method to login current user
        login(request, user)
        data = {"userName": username, "status": "Authenticated"}
    return JsonResponse(data)


# `logout_request` view to handle sign out request
@csrf_exempt
def logout_request(request):
    logout(request)
    return JsonResponse({"status": 200, "result": "success",
                         "message": "Logged out"})


# `registration` view to handle sign up request
@csrf_exempt
def registration(request):
    data = json.loads(request.body)
    username = data.get("userName") or data.get("username")
    first_name = data.get("firstName", "")
    last_name = data.get("lastName", "")
    email = data.get("email", "")
    password = data.get("password")

    if not username or not password:
        return JsonResponse({"status": 400, "result": "failure",
                             "message": "Username and password are required"})
    if User.objects.filter(username=username).exists():
        return JsonResponse({"status": 409, "result": "failure",
                             "message": f"User {username} already exists"})

    user = User.objects.create_user(
        username=username, first_name=first_name, last_name=last_name,
        email=email, password=password)
    login(request, user)
    return JsonResponse({"status": 200, "result": "success",
                         "userName": username,
                         "firstName": first_name, "lastName": last_name})


# `get_dealerships` view: list of dealerships (optionally filtered by state).
# Proxies the Node.js/MongoDB API; React expects {status: 200, dealers: [...]}.
def get_dealerships(request, state=None):
    try:
        if state is not None and str(state).lower() != "all":
            dealers = get_request(f"/fetchDealers/{state}")
        else:
            dealers = get_request("/fetchDealers")
    except Exception as exc:  # pragma: no cover - surfaced to the UI
        logger.warning("get_dealerships failed: %s", exc)
        return JsonResponse({"status": 500, "dealers": []})
    if not isinstance(dealers, list):
        dealers = [dealers]
    return JsonResponse({"status": 200, "dealers": dealers})


# `get_dealer_details` view: one dealership by id.
# React expects {status: 200, dealer: [...]}.
def get_dealer_details(request, dealer_id):
    try:
        dealer = get_request(f"/fetchDealer/{dealer_id}")
    except Exception as exc:  # pragma: no cover
        logger.warning("get_dealer_details failed: %s", exc)
        return JsonResponse({"status": 500, "dealer": []})
    if not isinstance(dealer, list):
        dealer = [dealer]
    return JsonResponse({"status": 200, "dealer": dealer})


# `get_dealer_reviews` view: reviews of a dealership, each enriched with the
# sentiment computed by the Flask/VADER microservice.
def get_dealer_reviews(request, dealer_id):
    try:
        reviews = get_request(f"/fetchReviews/dealer/{dealer_id}")
    except Exception as exc:  # pragma: no cover
        logger.warning("get_dealer_reviews failed: %s", exc)
        return JsonResponse({"status": 500, "reviews": []})
    if not isinstance(reviews, list):
        reviews = [reviews]
    for review in reviews:
        try:
            review["sentiment"] = analyze_review_sentiments(
                review.get("review", ""))
        except Exception as exc:  # pragma: no cover
            logger.warning("sentiment analysis failed: %s", exc)
            review["sentiment"] = "neutral"
    return JsonResponse({"status": 200, "reviews": reviews})


# `add_review` view: submit a new review through the Node.js API.
@csrf_exempt
def add_review(request):
    data = json.loads(request.body)
    try:
        result = post_review(data)
    except Exception as exc:  # pragma: no cover
        logger.warning("add_review failed: %s", exc)
        return JsonResponse({"status": 500, "result": {}})
    return JsonResponse({"status": 200, "result": result})


# `get_all_carmakes` view: every car make/model in the Django database.
# React expects {CarModels: [{CarMake, CarModel}, ...]}.
def get_all_carmakes(request):
    car_models = [
        {"CarMake": cm.car_make.name, "CarModel": cm.name,
         "Year": cm.year, "Type": cm.type}
        for cm in CarModel.objects.select_related("car_make").order_by(
            "car_make__name", "name")
    ]
    return JsonResponse({"status": 200, "CarModels": car_models})
