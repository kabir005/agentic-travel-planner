# agents/schemas.py
from pydantic import BaseModel, Field
from typing import List, Dict, Any

class TripResult(BaseModel):
    intent: Dict[str, Any]
    flights: List[Dict[str, Any]]
    hotels: List[Dict[str, Any]]
    activities: List[Dict[str, Any]]
    bookings: Dict[str, Any]
    itinerary_html: str
