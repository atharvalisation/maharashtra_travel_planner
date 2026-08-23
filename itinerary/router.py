# -*- coding: utf-8 -*-
"""
Itinerary Route & Travel Distance Estimator.
Uses authoritative Route table data first, falling back to Haversine distance
and realistic speed approximations (30 km/h hill/city roads, Rs 20/km transport cost).
"""
import math
from models import Route

def haversine_distance(coord1_str, coord2_str):
    """
    Calculates great-circle distance in kilometers between two lat/long points.
    """
    try:
        lat1, lon1 = [float(x.strip()) for x in coord1_str.split(',')]
        lat2, lon2 = [float(x.strip()) for x in coord2_str.split(',')]
    except Exception:
        return 5.0  # fallback 5km default

    # Earth radius in kilometers
    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2.0)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2.0)**2
    c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
    return max(round(R * c, 1), 1.0)

def get_route_info(destination_id, from_name, to_name, from_coords=None, to_coords=None):
    """
    Looks up pre-calculated route from the authoritative dataset,
    or estimates realistic travel time and cost.
    
    Returns:
        dict: {'distance_km': float, 'travel_time_min': int, 'transport_cost_inr': float}
    """
    # Check Route table in both directions
    r = Route.query.filter(
        Route.destination_id == destination_id,
        ((Route.from_attraction == from_name) & (Route.to_attraction == to_name)) |
        ((Route.from_attraction == to_name) & (Route.to_attraction == from_name))
    ).first()

    if r:
        return {
            'distance_km': r.distance_km,
            'travel_time_min': r.travel_time_min,
            'transport_cost_inr': r.indicative_transport_cost_inr
        }

    # Haversine estimation fallback
    if from_coords and to_coords:
        dist = haversine_distance(from_coords, to_coords)
    else:
        dist = 8.0

    # Approx average speed 25-30 km/h in hill stations and coastal curves
    travel_time = max(int(round((dist / 25.0) * 60)), 15)
    # Approx local transport rate: Base Rs 50 + Rs 18 per km
    cost = round(max(50.0 + (dist * 18.0), 50.0), 0)

    return {
        'distance_km': dist,
        'travel_time_min': travel_time,
        'transport_cost_inr': cost
    }
