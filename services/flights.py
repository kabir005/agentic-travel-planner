import os, requests
from .providers import using_mocks, mock_flights

def search_flights(origin, destination, depart_date, return_date, budget_inr):
    if using_mocks():
        return mock_flights(origin, destination, depart_date, return_date, budget_inr)
    # Example skeleton for real provider (replace with actual API)
    api_key = os.getenv("FLIGHT_API_KEY")
    url = "https://api.example.com/flights/search"
    params = dict(origin=origin, destination=destination, depart=depart_date, return_date=return_date, currency="INR", max_price=budget_inr)
    headers = {"Authorization": f"Bearer {api_key}"}
    resp = requests.get(url, params=params, headers=headers, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    # Map provider schema to our schema
    return data.get("flights", [])