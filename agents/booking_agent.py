from services.booking import book_flight, book_hotel, book_activity

def auto_book(flights, hotels, activities, traveler_name="Guest"):
    bookings = {"flight": None, "hotel": None, "activities": []}
    if flights:
        bookings["flight"] = book_flight(flights[0], traveler_name)
    if hotels:
        bookings["hotel"] = book_hotel(hotels[0], traveler_name)
    for day_plan in activities:
        for item in day_plan.get("plans", []):
            bookings["activities"].append(book_activity(item, traveler_name, day_plan.get("day")))
    return bookings