import math
from .data_store import NGOS

def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    dLat = math.radians(lat2 - lat1)
    dLon = math.radians(lon2 - lon1)

    a = math.sin(dLat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dLon/2)**2
    return R * 2 * math.asin(math.sqrt(a))



def find_nearby_ngos(r_lat, r_lon, food_type, quantity, max_distance=10):
    result = []

    for ngo in NGOS:

        # ✅ food type filter
        if food_type not in ngo["food_type"]:
            continue

        # ✅ capacity filter
        if ngo["capacity"] < quantity:
            continue

        # ✅ distance calculation
        distance = haversine(r_lat, r_lon, ngo["lat"], ngo["lon"])

        # ✅ only nearby NGOs
        if distance <= max_distance:
            result.append({
                "name": ngo["name"],
                "distance": round(distance, 2)
            })

    # ✅ sort by nearest first
    result.sort(key=lambda x: x["distance"])

    return result