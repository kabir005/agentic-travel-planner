import os, requests
from .providers import using_mocks, mock_activities

def search_activities(city, days, interests):
    if using_mocks():
        return mock_activities(city, days, interests)
    api_key = os.getenv("ACTIVITIES_API_KEY")
    url = "https://api.example.com/activities/search"
    # url = "https://api.getyourguide.com/1/bookings"
    payload = {"city":city, "days":days, "interests":list(interests)}
    headers = {"Authorization": f"Bearer {api_key}"}
    resp = requests.post(url, json=payload, headers=headers, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    return data.get("activities_by_day", [])