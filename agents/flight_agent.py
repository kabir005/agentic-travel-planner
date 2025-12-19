from services.flights import search_flights
def find_flights(intent):
    return search_flights(
        origin=intent.origin or "DEL",
        destination="KUU" if intent.destination.lower()=="manali" else intent.destination,
        depart_date=intent.start_date or "2025-10-01",
        return_date=None,
        budget_inr=intent.budget_inr,
    )