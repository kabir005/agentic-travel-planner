import uuid, datetime

def book_flight(selected_flight, passenger):
    # Replace with real booking API call; here we simulate a confirmation
    return {
        "booking_id": str(uuid.uuid4()),
        "type": "flight",
        "airline": selected_flight.get("airline"),
        "flight_no": selected_flight.get("flight_no"),
        "passenger": passenger,
        "status": "CONFIRMED",
        "issued_at": datetime.datetime.utcnow().isoformat() + "Z"
    }

def book_hotel(selected_hotel, guest_name):
    return {
        "booking_id": str(uuid.uuid4()),
        "type": "hotel",
        "hotel": selected_hotel.get("name"),
        "guest": guest_name,
        "status": "CONFIRMED"
    }

def book_activity(activity, guest_name, day):
    return {
        "booking_id": str(uuid.uuid4()),
        "type": "activity",
        "activity": activity.get("title"),
        "guest": guest_name,
        "day": day,
        "status": "CONFIRMED"
    }