RESTAURANTS = {
    "R001": {"lat": 28.6139, "lon": 77.2090},  # Central Delhi
    "R002": {"lat": 28.7041, "lon": 77.1025},  # North Delhi
    "R003": {"lat": 28.5355, "lon": 77.3910},  # Noida
    "R004": {"lat": 28.4595, "lon": 77.0266},  # Gurgaon
    "R005": {"lat": 28.6692, "lon": 77.4538},  # Ghaziabad
    "R006": {"lat": 28.4089, "lon": 77.3178},  # Faridabad
    "R007": {"lat": 28.7510, "lon": 77.1177},  # Outer North
    "R008": {"lat": 28.6280, "lon": 77.3649},  # East Delhi
    "R009": {"lat": 28.5500, "lon": 76.9500},  # West Delhi
    "R010": {"lat": 28.6200, "lon": 77.4500},  # Far East

    "R011": {"lat": 28.5900, "lon": 77.2300},  # South Delhi
    "R012": {"lat": 28.7300, "lon": 77.1500},  # North-West
    "R013": {"lat": 28.5000, "lon": 77.2000},  # South
    "R014": {"lat": 28.6500, "lon": 77.3000},  # East-Central
    "R015": {"lat": 28.5700, "lon": 77.4000},  # Noida Extension

    "R016": {"lat": 28.7000, "lon": 77.3000},  # North-East
    "R017": {"lat": 28.4800, "lon": 77.1000},  # South-West
    "R018": {"lat": 28.6200, "lon": 77.1000},  # West-Central
    "R019": {"lat": 28.6600, "lon": 77.5000},  # Far East (outer)
    "R020": {"lat": 28.5200, "lon": 77.0000}   # Extreme South-West
}


# this is the ngo wala part 

import json
import os

# Get correct path to JSON file
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
json_path = os.path.join(BASE_DIR, "data", "ngos.json")

# Load NGO data
with open(json_path, "r") as f:
    NGOS = json.load(f)