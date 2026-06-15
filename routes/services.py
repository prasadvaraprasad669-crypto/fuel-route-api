import os
import openrouteservice
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("ORS_API_KEY")

client = openrouteservice.Client(key=API_KEY)


def get_route(start_coords, end_coords):
    route = client.directions(
        coordinates=[start_coords, end_coords],
        profile='driving-car',
        format='geojson'
    )

    distance_meters = route["features"][0]["properties"]["summary"]["distance"]

    distance_miles = distance_meters * 0.000621371

    return {
        "distance_miles": round(distance_miles, 2),
        "route": route
    }