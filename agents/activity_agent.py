from services.activities import search_activities

def find_activities(intent):
    interests = intent.interests or ["sightseeing"]
    return search_activities(intent.destination, intent.days, interests)