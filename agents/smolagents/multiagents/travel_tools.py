import math
from smolagents import tool

@tool
def calc_cargo_travel_time(
    origin_coords: tuple[float, float],
    destination_coords: tuple[float, float],
    cruising_speed_kmh: float = 750.0
) -> float:
    """
    Calculate estimated cargo plane travel time between two coordinates.

    Args:
        origin_coords: Starting (latitude, longitude).
        destination_coords: Destination (latitude, longitude).
        cruising_speed_kmh: Cargo plane cruising speed in km/h.

    Returns:
        Estimated travel time in hours.
    """

    # Haversine's Formula to calulate the great-circular distance
    lat1, lon1 = map(math.radians, origin_coords)
    lat2, lon2 = map(math.radians, destination_coords)

    earth_radius = 6371.0

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(dlon / 2) ** 2
    )

    a = min(1.0, max(0.0, a))

    c = 2 * math.asin(math.sqrt(a))

    distance = earth_radius * c

    actual_distance = distance * 1.1

    travel_time = (actual_distance / cruising_speed_kmh) + 1.0

    return round(travel_time, 2)