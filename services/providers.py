import os, random, datetime

def using_mocks():
    return not (os.getenv("FLIGHT_API_KEY") or os.getenv("HOTEL_API_KEY") or os.getenv("ACTIVITIES_API_KEY"))

# Utility for date ranges
def date_range(start_date_str, days):
    start = datetime.datetime.fromisoformat(start_date_str)
    return [(start + datetime.timedelta(days=i)).date().isoformat() for i in range(days)]

# --- Mock Data Generators ---
def mock_flights(origin="DEL", destination="KUU", depart="2025-10-01", return_date=None, budget_inr=15000):
    base_price = max(3000, int(budget_inr/3))
    return [
        {"airline":"IndiGo","flight_no":"6E-321","origin":origin,"destination":destination,"depart":depart,"price_inr":base_price,"duration":"1h 30m","stops":0},
        {"airline":"Vistara","flight_no":"UK-201","origin":origin,"destination":destination,"depart":depart,"price_inr":base_price+1200,"duration":"1h 40m","stops":0},
        {"airline":"Air India","flight_no":"AI-118","origin":origin,"destination":destination,"depart":depart,"price_inr":base_price-500,"duration":"1h 45m","stops":1},
    ]

def mock_hotels(city="Manali", check_in="2025-10-01", nights=2, budget_inr=15000):
    nightly = max(800, int(budget_inr / max(nights,1) / 2))
    return [
        {"name":"Cafe View Lodge","city":city,"check_in":check_in,"nights":nights,"price_inr":nightly*nights,"rating":4.3,"amenities":["Wifi","Breakfast","Mountain View"]},
        {"name":"Adventure Inn","city":city,"check_in":check_in,"nights":nights,"price_inr":int(nightly*0.8)*nights,"rating":4.1,"amenities":["Wifi","Near River","Cafe Nearby"]},
        {"name":"Budget Stay Manali","city":city,"check_in":check_in,"nights":nights,"price_inr":int(nightly*0.6)*nights,"rating":3.8,"amenities":["Wifi"]},
    ]

def mock_activities(city="Manali", days=3, interests=("adventure","cafes")):
    catalog = {
        "adventure":[
            {"title":"Paragliding at Solang Valley","price_inr":1800},
            {"title":"River Rafting (Beas)","price_inr":1200},
            {"title":"Zorbing & ATV Ride","price_inr":900}
        ],
        "cafes":[
            {"title":"Cafe 1947 Dinner","price_inr":700},
            {"title":"The Johnson's Cafe Lunch","price_inr":600},
            {"title":"Drifter's Cafe Breakfast","price_inr":350}
        ],
        "sightseeing":[
            {"title":"Hadimba Temple Visit","price_inr":0},
            {"title":"Old Manali Walk","price_inr":0},
            {"title":"Mall Road Evening","price_inr":0}
        ]
    }
    out = []
    for i in range(days):
        todays = []
        for key in interests:
            todays.append(random.choice(catalog.get(key, catalog["sightseeing"])))
        out.append({"day": i+1, "plans": todays})
    return out