import os, requests
from .providers import using_mocks, mock_hotels

def search_hotels(city, check_in, nights, budget_inr):
    if using_mocks():
        return mock_hotels(city, check_in, nights, budget_inr)
    api_key = os.getenv("HOTEL_API_KEY")
    url = "https://api.example.com/hotels/search"
    params = dict(city=city, check_in=check_in, nights=nights, currency="INR", max_price=budget_inr)
    headers = {"x-api-key": api_key}
    resp = requests.get(url, params=params, headers=headers, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    return data.get("hotels", [])