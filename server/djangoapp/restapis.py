"""HTTP helpers for the capstone microservices.

The Django app proxies dealer/review data to the Node.js + MongoDB API
(`backend_url`) and review sentiment to the Flask VADER service
(`sentiment_analyzer_url`). Both URLs come from djangoapp/.env.
"""
import json as jsonlib
import os

import requests
from dotenv import load_dotenv

load_dotenv()

backend_url = os.getenv(
    'backend_url', default="http://localhost:3030")
sentiment_analyzer_url = os.getenv(
    'sentiment_analyzer_url',
    default="http://localhost:5050/")


def get_request(endpoint, **kwargs):
    """GET <backend_url><endpoint> and return the parsed JSON body."""
    url = backend_url + endpoint
    params = {k: v for k, v in kwargs.items() if v is not None}
    resp = requests.get(url, params=params or None, timeout=15)
    resp.raise_for_status()
    return resp.json()


def analyze_review_sentiments(text):
    """Return the sentiment ("positive"/"negative"/"neutral") of `text`."""
    url = sentiment_analyzer_url + "analyze/" + text
    resp = requests.get(url, timeout=15)
    resp.raise_for_status()
    data = resp.json()
    return data.get("sentiment", "neutral")


def post_review(data_dict):
    """POST a review dict to the Node.js API and return its JSON body."""
    resp = requests.post(
        backend_url + "/insert_review",
        data=jsonlib.dumps(data_dict),
        headers={"Content-Type": "application/json"},
        timeout=15,
    )
    resp.raise_for_status()
    return resp.json()
