import requests
import os

MAPS_API_KEY = os.environ.get('GOOGLE_MAPS_API_KEY', '')

def get_directions(origin_lat, origin_lng, dest_lat, dest_lng):
    """Get directions from origin to destination."""
    if not MAPS_API_KEY:
        return {"error": "Google Maps API key not configured"}
    url = "https://maps.googleapis.com/maps/api/directions/json"
    params = {
        "origin": f"{origin_lat},{origin_lng}",
        "destination": f"{dest_lat},{dest_lng}",
        "mode": "driving",
        "key": MAPS_API_KEY
    }
    response = requests.get(url, params=params)
    return response.json()

def get_nearby_booths(lat, lng, radius=5000):
    """Find polling booths near a given location."""
    from utils.file_handler import read_booths
    import math
    booths = read_booths()
    nearby = []
    for booth in booths:
        dist = _haversine(lat, lng, booth['lat'], booth['lng'])
        if dist <= radius / 1000:
            booth_copy = dict(booth)
            booth_copy['distance_km'] = round(dist, 2)
            nearby.append(booth_copy)
    return sorted(nearby, key=lambda x: x['distance_km'])

def _haversine(lat1, lon1, lat2, lon2):
    """Calculate distance in km between two coordinates."""
    R = 6371
    import math
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlambda/2)**2
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
