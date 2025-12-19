from services.hotels import search_hotels

def find_hotels(intent):
    nights = max(1, intent.days - 1)
    return search_hotels(
        city=intent.destination,
        check_in=intent.start_date or "2025-10-01",
        nights=nights,
        budget_inr=intent.budget_inr
    )