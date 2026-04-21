import math
from .data_store import NGOS

def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    dLat = math.radians(lat2 - lat1)
    dLon = math.radians(lon2 - lon1)

    a = math.sin(dLat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dLon/2)**2
    return R * 2 * math.asin(math.sqrt(a))



def find_nearby_ngos(r_lat, r_lon, food_type, quantity, max_distance=50):
    result = []

    for ngo in NGOS:

        # ✅ food type filter (allow partial matches)
        has_food_type = False
        for ngo_food_type in ngo["food_type"]:
            if food_type.lower() in ngo_food_type.lower() or ngo_food_type.lower() in food_type.lower():
                has_food_type = True
                break
        
        # If exact match not found, accept non-veg NGOs for veg food (but not vice versa)
        if not has_food_type:
            if food_type.lower() == "veg" and "non-veg" not in [f.lower() for f in ngo["food_type"]]:
                continue
            elif food_type.lower() != "veg":
                continue

        # ✅ distance calculation
        distance = haversine(r_lat, r_lon, ngo["lat"], ngo["lon"])

        # ✅ only nearby NGOs
        if distance <= max_distance:
            result.append({
                "name": ngo["name"],
                "distance": round(distance, 2),
                "capacity": ngo["capacity"]
            })

    # ✅ sort by nearest first
    result.sort(key=lambda x: x["distance"])

    return result