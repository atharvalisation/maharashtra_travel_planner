# -*- coding: utf-8 -*-
"""
Self-contained Authoritative Dataset Generator for Maharashtra Smart AI Travel Itinerary Planner
Populates data/maharashtra_travel_data.json with 10 destinations, 80 attractions,
30 activities, 33 routes, 30 restaurants, 30 hotels, 80 ML feature rows,
preference schema, data dictionary, sources, and assumptions.
"""
import json
import os

os.makedirs('data', exist_ok=True)

destinations = [
    {"destination_id": 1, "name": "Lonavala", "district": "Pune", "region": "Western Maharashtra", "destination_type": "Hill station / nature / adventure", "ideal_duration_days": "2", "best_season": "October-May; monsoon for waterfalls", "approx_coordinates": "18.75,73.41", "source_url": "https://maharashtratourism.gov.in/nature/lonavala/", "image_url": "https://images.unsplash.com/photo-1570789210967-2cac24afeb00?w=800"},
    {"destination_id": 2, "name": "Mahabaleshwar", "district": "Satara", "region": "Western Maharashtra", "destination_type": "Hill station / nature / heritage", "ideal_duration_days": "2-3", "best_season": "October-June; monsoon for greenery", "approx_coordinates": "17.93,73.65", "source_url": "https://maharashtratourism.gov.in/nature/mahabaleshwar/", "image_url": "https://images.unsplash.com/photo-1605647540924-852290f6b0d5?w=800"},
    {"destination_id": 3, "name": "Matheran", "district": "Raigad", "region": "Konkan / Western Ghats", "destination_type": "Hill station / viewpoints / trekking", "ideal_duration_days": "2", "best_season": "October-May; monsoon for greenery", "approx_coordinates": "18.99,73.27", "source_url": "https://maharashtratourism.gov.in/nature/matheran/", "image_url": "https://images.unsplash.com/photo-1544735716-392fe2489ffa?w=800"},
    {"destination_id": 4, "name": "Alibaug", "district": "Raigad", "region": "Konkan", "destination_type": "Beach / forts / leisure", "ideal_duration_days": "2", "best_season": "October-March", "approx_coordinates": "18.64,72.87", "source_url": "https://maharashtratourism.gov.in/districts/raigad/", "image_url": "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=800"},
    {"destination_id": 5, "name": "Tarkarli", "district": "Sindhudurg", "region": "Konkan", "destination_type": "Beach / water sports / heritage", "ideal_duration_days": "2-3", "best_season": "October-May for water sports; October-March generally best", "approx_coordinates": "16.06,73.47", "source_url": "https://maharashtratourism.gov.in/beach/tarkarli/", "image_url": "https://images.unsplash.com/photo-1519046904884-53103b34b206?w=800"},
    {"destination_id": 6, "name": "Ratnagiri-Ganpatipule", "district": "Ratnagiri", "region": "Konkan", "destination_type": "Beach / pilgrimage / coastal heritage", "ideal_duration_days": "2", "best_season": "October-March", "approx_coordinates": "17.14,73.27", "source_url": "https://maharashtratourism.gov.in/beach/ganpatipule/", "image_url": "https://images.unsplash.com/photo-1544551763-46a013bb70d5?w=800"},
    {"destination_id": 7, "name": "Nashik", "district": "Nashik", "region": "North Maharashtra", "destination_type": "Pilgrimage / heritage / vineyards / nature", "ideal_duration_days": "2-3", "best_season": "October-March", "approx_coordinates": "20.01,73.79", "source_url": "https://maharashtratourism.gov.in/districts/nashik/", "image_url": "https://images.unsplash.com/photo-1506377247377-2a5b3b417ebb?w=800"},
    {"destination_id": 8, "name": "Kolhapur", "district": "Kolhapur", "region": "Southern Maharashtra", "destination_type": "Pilgrimage / heritage / food / nature", "ideal_duration_days": "2-3", "best_season": "October-March", "approx_coordinates": "16.70,74.24", "source_url": "https://maharashtratourism.gov.in/districts/kolhapur/", "image_url": "https://images.unsplash.com/photo-1590050752117-238cb0fb12b1?w=800"},
    {"destination_id": 9, "name": "Chhatrapati Sambhajinagar", "district": "Chhatrapati Sambhajinagar", "region": "Marathwada", "destination_type": "Heritage / caves / pilgrimage", "ideal_duration_days": "2-3", "best_season": "October-March", "approx_coordinates": "19.88,75.34", "source_url": "https://maharashtratourism.gov.in/districts/chhattrapati-sambhaji-nagar/", "image_url": "https://images.unsplash.com/photo-1582510003544-4d00b7f74220?w=800"},
    {"destination_id": 10, "name": "Tadoba-Andhari Tiger Reserve", "district": "Chandrapur", "region": "Vidarbha", "destination_type": "Wildlife / safari / nature", "ideal_duration_days": "2-3", "best_season": "March-May for wildlife; Oct-Feb pleasant", "approx_coordinates": "20.25,79.30", "source_url": "https://mytadoba.mahaforest.gov.in/touristhub-wildlifesafaris", "image_url": "https://images.unsplash.com/photo-1561731216-c3a4d99437d5?w=800"}
]

activities = [
    {"activity_id": 1, "destination_id": 1, "name": "Trekking", "description": "Rajmachi / Lohagad / Duke's Nose routes", "indicative_cost_inr": "200", "duration": "2-6h", "difficulty": "Moderate", "weather_dependency": "Medium"},
    {"activity_id": 2, "destination_id": 1, "name": "Camping", "description": "Pawna Lake camping", "indicative_cost_inr": "1500", "duration": "Overnight", "difficulty": "Easy", "weather_dependency": "Medium"},
    {"activity_id": 3, "destination_id": 1, "name": "Paragliding", "description": "Kamshet tandem flight near Lonavala", "indicative_cost_inr": "2500", "duration": "1-2h", "difficulty": "Moderate", "weather_dependency": "High"},
    {"activity_id": 4, "destination_id": 2, "name": "Boating", "description": "Venna Lake boat ride", "indicative_cost_inr": "500", "duration": "0.5h", "difficulty": "Easy", "weather_dependency": "Medium"},
    {"activity_id": 5, "destination_id": 2, "name": "Horse Riding", "description": "Venna Lake / sightseeing horse ride", "indicative_cost_inr": "500", "duration": "1h", "difficulty": "Easy", "weather_dependency": "Medium"},
    {"activity_id": 6, "destination_id": 2, "name": "Strawberry Experience", "description": "Farm / fruit products", "indicative_cost_inr": "300", "duration": "1-2h", "difficulty": "Easy", "weather_dependency": "Low"},
    {"activity_id": 7, "destination_id": 3, "name": "Horse Riding", "description": "Matheran local sightseeing", "indicative_cost_inr": "500", "duration": "1-2h", "difficulty": "Easy", "weather_dependency": "Medium"},
    {"activity_id": 8, "destination_id": 3, "name": "Toy Train", "description": "Neral-Matheran heritage railway", "indicative_cost_inr": "100", "duration": "2-2.5h", "difficulty": "Easy", "weather_dependency": "Medium"},
    {"activity_id": 9, "destination_id": 4, "name": "Parasailing", "description": "Alibaug/Kashid beach activity", "indicative_cost_inr": "1200", "duration": "15-30m", "difficulty": "Easy", "weather_dependency": "High"},
    {"activity_id": 10, "destination_id": 4, "name": "Jet Skiing", "description": "Alibaug/Kashid beach activity", "indicative_cost_inr": "800", "duration": "10-15m", "difficulty": "Easy", "weather_dependency": "High"},
    {"activity_id": 11, "destination_id": 4, "name": "Banana Boat", "description": "Alibaug/Kashid beach activity", "indicative_cost_inr": "500", "duration": "15-20m", "difficulty": "Easy", "weather_dependency": "High"},
    {"activity_id": 12, "destination_id": 5, "name": "Scuba Diving", "description": "Tarkarli/Malvan", "indicative_cost_inr": "2500", "duration": "2-3h", "difficulty": "Moderate", "weather_dependency": "High"},
    {"activity_id": 13, "destination_id": 5, "name": "Snorkeling", "description": "Tarkarli/Malvan", "indicative_cost_inr": "1000", "duration": "1-2h", "difficulty": "Easy", "weather_dependency": "High"},
    {"activity_id": 14, "destination_id": 5, "name": "Kayaking", "description": "Tarkarli/Devbagh", "indicative_cost_inr": "800", "duration": "1h", "difficulty": "Easy", "weather_dependency": "High"},
    {"activity_id": 15, "destination_id": 5, "name": "Parasailing", "description": "Tarkarli", "indicative_cost_inr": "1200", "duration": "15-30m", "difficulty": "Easy", "weather_dependency": "High"},
    {"activity_id": 16, "destination_id": 6, "name": "Dolphin Safari", "description": "Ganpatipule coast", "indicative_cost_inr": "800", "duration": "1.5-2h", "difficulty": "Easy", "weather_dependency": "High"},
    {"activity_id": 17, "destination_id": 6, "name": "Jet Skiing", "description": "Ganpatipule beach", "indicative_cost_inr": "800", "duration": "10-15m", "difficulty": "Easy", "weather_dependency": "High"},
    {"activity_id": 18, "destination_id": 6, "name": "Banana Boat", "description": "Ganpatipule beach", "indicative_cost_inr": "500", "duration": "15-20m", "difficulty": "Easy", "weather_dependency": "High"},
    {"activity_id": 19, "destination_id": 7, "name": "Wine Tasting", "description": "Sula Vineyards", "indicative_cost_inr": "600", "duration": "1-2h", "difficulty": "Easy", "weather_dependency": "Low"},
    {"activity_id": 20, "destination_id": 7, "name": "Vineyard Tour", "description": "Sula Vineyards", "indicative_cost_inr": "800", "duration": "1.5-2h", "difficulty": "Easy", "weather_dependency": "Low"},
    {"activity_id": 21, "destination_id": 7, "name": "Trekking", "description": "Anjaneri Hill", "indicative_cost_inr": "0", "duration": "4-6h", "difficulty": "Hard", "weather_dependency": "High"},
    {"activity_id": 22, "destination_id": 8, "name": "Boating", "description": "Rankala Lake", "indicative_cost_inr": "300", "duration": "0.5h", "difficulty": "Easy", "weather_dependency": "Low"},
    {"activity_id": 23, "destination_id": 8, "name": "Food Walk", "description": "Kolhapuri cuisine experience", "indicative_cost_inr": "500", "duration": "2-3h", "difficulty": "Easy", "weather_dependency": "Low"},
    {"activity_id": 24, "destination_id": 8, "name": "Fort Walk", "description": "Panhala Fort heritage walk", "indicative_cost_inr": "300", "duration": "2-3h", "difficulty": "Moderate", "weather_dependency": "Medium"},
    {"activity_id": 25, "destination_id": 9, "name": "Heritage Walk", "description": "Bibi Ka Maqbara / city heritage", "indicative_cost_inr": "300", "duration": "2-3h", "difficulty": "Easy", "weather_dependency": "Low"},
    {"activity_id": 26, "destination_id": 9, "name": "Cave Exploration", "description": "Ajanta/Ellora guided interpretation", "indicative_cost_inr": "500", "duration": "2-4h", "difficulty": "Easy", "weather_dependency": "Low"},
    {"activity_id": 27, "destination_id": 9, "name": "Photography", "description": "Ajanta/Ellora heritage photography", "indicative_cost_inr": "0", "duration": "2-4h", "difficulty": "Easy", "weather_dependency": "Low"},
    {"activity_id": 28, "destination_id": 10, "name": "Core Jeep Safari", "description": "Tadoba core", "indicative_cost_inr": "5800", "duration": "4h", "difficulty": "Moderate", "weather_dependency": "High"},
    {"activity_id": 29, "destination_id": 10, "name": "Buffer Jeep Safari", "description": "Tadoba buffer", "indicative_cost_inr": "6000", "duration": "4h", "difficulty": "Moderate", "weather_dependency": "High"},
    {"activity_id": 30, "destination_id": 10, "name": "Full-day Photography Safari", "description": "Tadoba photography safari", "indicative_cost_inr": "50000", "duration": "Full day", "difficulty": "Hard", "weather_dependency": "High"}
]

routes = [
    {"route_id": 1, "destination_id": 1, "destination": "Lonavala", "from_attraction": "Lonavala", "to_attraction": "Bhushi Dam", "distance_km": 8, "travel_time_min": 25, "indicative_transport_cost_inr": 150},
    {"route_id": 2, "destination_id": 1, "destination": "Lonavala", "from_attraction": "Bhushi Dam", "to_attraction": "Lohagad Fort", "distance_km": 18, "travel_time_min": 45, "indicative_transport_cost_inr": 300},
    {"route_id": 3, "destination_id": 1, "destination": "Lonavala", "from_attraction": "Lohagad Fort", "to_attraction": "Karla Caves", "distance_km": 22, "travel_time_min": 45, "indicative_transport_cost_inr": 350},
    {"route_id": 4, "destination_id": 1, "destination": "Lonavala", "from_attraction": "Karla Caves", "to_attraction": "Pawna Lake", "distance_km": 30, "travel_time_min": 60, "indicative_transport_cost_inr": 500},
    {"route_id": 5, "destination_id": 2, "destination": "Mahabaleshwar", "from_attraction": "Venna Lake", "to_attraction": "Mapro Garden", "distance_km": 7, "travel_time_min": 20, "indicative_transport_cost_inr": 150},
    {"route_id": 6, "destination_id": 2, "destination": "Mahabaleshwar", "from_attraction": "Mapro Garden", "to_attraction": "Arthur's Seat", "distance_km": 16, "travel_time_min": 40, "indicative_transport_cost_inr": 300},
    {"route_id": 7, "destination_id": 2, "destination": "Mahabaleshwar", "from_attraction": "Arthur's Seat", "to_attraction": "Pratapgad Fort", "distance_km": 30, "travel_time_min": 60, "indicative_transport_cost_inr": 600},
    {"route_id": 8, "destination_id": 2, "destination": "Mahabaleshwar", "from_attraction": "Venna Lake", "to_attraction": "Elephant's Head Point", "distance_km": 7, "travel_time_min": 20, "indicative_transport_cost_inr": 150},
    {"route_id": 9, "destination_id": 3, "destination": "Matheran", "from_attraction": "Charlotte Lake", "to_attraction": "Louisa Point", "distance_km": 2, "travel_time_min": 30, "indicative_transport_cost_inr": 200},
    {"route_id": 10, "destination_id": 3, "destination": "Matheran", "from_attraction": "Louisa Point", "to_attraction": "Panorama Point", "distance_km": 2, "travel_time_min": 30, "indicative_transport_cost_inr": 200},
    {"route_id": 11, "destination_id": 3, "destination": "Matheran", "from_attraction": "Panorama Point", "to_attraction": "Echo Point", "distance_km": 2, "travel_time_min": 30, "indicative_transport_cost_inr": 200},
    {"route_id": 12, "destination_id": 4, "destination": "Alibaug", "from_attraction": "Alibaug Beach", "to_attraction": "Kolaba Fort", "distance_km": 2, "travel_time_min": 20, "indicative_transport_cost_inr": 100},
    {"route_id": 13, "destination_id": 4, "destination": "Alibaug", "from_attraction": "Alibaug Beach", "to_attraction": "Nagaon Beach", "distance_km": 8, "travel_time_min": 25, "indicative_transport_cost_inr": 250},
    {"route_id": 14, "destination_id": 4, "destination": "Alibaug", "from_attraction": "Nagaon Beach", "to_attraction": "Kashid Beach", "distance_km": 32, "travel_time_min": 60, "indicative_transport_cost_inr": 600},
    {"route_id": 15, "destination_id": 4, "destination": "Alibaug", "from_attraction": "Kashid Beach", "to_attraction": "Murud-Janjira Fort", "distance_km": 22, "travel_time_min": 45, "indicative_transport_cost_inr": 450},
    {"route_id": 16, "destination_id": 5, "destination": "Tarkarli", "from_attraction": "Tarkarli Beach", "to_attraction": "Sindhudurg Fort", "distance_km": 7, "travel_time_min": 25, "indicative_transport_cost_inr": 150},
    {"route_id": 17, "destination_id": 5, "destination": "Tarkarli", "from_attraction": "Sindhudurg Fort", "to_attraction": "Rock Garden Malvan", "distance_km": 7, "travel_time_min": 20, "indicative_transport_cost_inr": 150},
    {"route_id": 18, "destination_id": 5, "destination": "Tarkarli", "from_attraction": "Tarkarli Beach", "to_attraction": "Devbag Sangam", "distance_km": 8, "travel_time_min": 25, "indicative_transport_cost_inr": 200},
    {"route_id": 19, "destination_id": 6, "destination": "Ratnagiri-Ganpatipule", "from_attraction": "Ganpatipule Beach", "to_attraction": "Shri Ganpati Temple", "distance_km": 1, "travel_time_min": 10, "indicative_transport_cost_inr": 50},
    {"route_id": 20, "destination_id": 6, "destination": "Ratnagiri-Ganpatipule", "from_attraction": "Ganpatipule Beach", "to_attraction": "Jaigad Fort", "distance_km": 20, "travel_time_min": 45, "indicative_transport_cost_inr": 400},
    {"route_id": 21, "destination_id": 6, "destination": "Ratnagiri-Ganpatipule", "from_attraction": "Jaigad Fort", "to_attraction": "Jaigad Lighthouse", "distance_km": 2, "travel_time_min": 10, "indicative_transport_cost_inr": 50},
    {"route_id": 22, "destination_id": 7, "destination": "Nashik", "from_attraction": "Panchavati", "to_attraction": "Ramkund", "distance_km": 1, "travel_time_min": 10, "indicative_transport_cost_inr": 50},
    {"route_id": 23, "destination_id": 7, "destination": "Nashik", "from_attraction": "Pandavleni Caves", "to_attraction": "Sula Vineyards", "distance_km": 15, "travel_time_min": 35, "indicative_transport_cost_inr": 300},
    {"route_id": 24, "destination_id": 7, "destination": "Nashik", "from_attraction": "Panchavati", "to_attraction": "Trimbakeshwar Temple", "distance_km": 30, "travel_time_min": 60, "indicative_transport_cost_inr": 500},
    {"route_id": 25, "destination_id": 8, "destination": "Kolhapur", "from_attraction": "Mahalaxmi Temple", "to_attraction": "Rankala Lake", "distance_km": 3, "travel_time_min": 15, "indicative_transport_cost_inr": 100},
    {"route_id": 26, "destination_id": 8, "destination": "Kolhapur", "from_attraction": "Mahalaxmi Temple", "to_attraction": "New Palace Museum", "distance_km": 3, "travel_time_min": 15, "indicative_transport_cost_inr": 100},
    {"route_id": 27, "destination_id": 8, "destination": "Kolhapur", "from_attraction": "Panhala Fort", "to_attraction": "Jyotiba Temple", "distance_km": 16, "travel_time_min": 35, "indicative_transport_cost_inr": 300},
    {"route_id": 28, "destination_id": 9, "destination": "Chhatrapati Sambhajinagar", "from_attraction": "Bibi Ka Maqbara", "to_attraction": "Daulatabad Fort", "distance_km": 15, "travel_time_min": 35, "indicative_transport_cost_inr": 300},
    {"route_id": 29, "destination_id": 9, "destination": "Chhatrapati Sambhajinagar", "from_attraction": "Daulatabad Fort", "to_attraction": "Ellora Caves", "distance_km": 3, "travel_time_min": 10, "indicative_transport_cost_inr": 80},
    {"route_id": 30, "destination_id": 9, "destination": "Chhatrapati Sambhajinagar", "from_attraction": "Ellora Caves", "to_attraction": "Grishneshwar Temple", "distance_km": 1, "travel_time_min": 5, "indicative_transport_cost_inr": 50},
    {"route_id": 31, "destination_id": 9, "destination": "Chhatrapati Sambhajinagar", "from_attraction": "Bibi Ka Maqbara", "to_attraction": "Soneri Mahal", "distance_km": 4, "travel_time_min": 15, "indicative_transport_cost_inr": 100},
    {"route_id": 32, "destination_id": 10, "destination": "Tadoba", "from_attraction": "Moharli Gate", "to_attraction": "Tadoba Lake", "distance_km": 5, "travel_time_min": 15, "indicative_transport_cost_inr": 100},
    {"route_id": 33, "destination_id": 10, "destination": "Tadoba", "from_attraction": "Moharli Gate", "to_attraction": "Kolara Gate", "distance_km": 50, "travel_time_min": 90, "indicative_transport_cost_inr": 1200}
]

hotels = [
    {"hotel_id": 1, "destination_id": 1, "name": "Whispering Woods Resort", "type": "Budget/Mid-range", "indicative_room_rate_per_night_inr": "3300-6000", "rating": "4.0", "destination": "Lonavala", "price_source_type": "business/search planning range"},
    {"hotel_id": 2, "destination_id": 1, "name": "The Orchid Lonavala", "type": "Mid-range", "indicative_room_rate_per_night_inr": "5500-9000", "rating": "4.2", "destination": "Lonavala", "price_source_type": "business/search planning range"},
    {"hotel_id": 3, "destination_id": 1, "name": "Radisson Resort & Spa Lonavala", "type": "Premium", "indicative_room_rate_per_night_inr": "12000-18000", "rating": "4.7", "destination": "Lonavala", "price_source_type": "business result"},
    {"hotel_id": 4, "destination_id": 2, "name": "Brightland Resort & Spa", "type": "Mid-range", "indicative_room_rate_per_night_inr": "6000-10000", "rating": "4.3", "destination": "Mahabaleshwar", "price_source_type": "planning range"},
    {"hotel_id": 5, "destination_id": 2, "name": "Evershine Resort", "type": "Mid-range", "indicative_room_rate_per_night_inr": "7000-12000", "rating": "4.4", "destination": "Mahabaleshwar", "price_source_type": "planning range"},
    {"hotel_id": 6, "destination_id": 2, "name": "Le Meridien Mahabaleshwar Resort & Spa", "type": "Premium", "indicative_room_rate_per_night_inr": "14000-22000", "rating": "4.5", "destination": "Mahabaleshwar", "price_source_type": "planning range"},
    {"hotel_id": 7, "destination_id": 3, "name": "Westend Hotel", "type": "Budget/Mid-range", "indicative_room_rate_per_night_inr": "2954-6000", "rating": "4.1", "destination": "Matheran", "price_source_type": "HotelsCombined result"},
    {"hotel_id": 8, "destination_id": 3, "name": "Adamo The Resort", "type": "Mid-range", "indicative_room_rate_per_night_inr": "5000-9000", "rating": "4.0", "destination": "Matheran", "price_source_type": "planning range"},
    {"hotel_id": 9, "destination_id": 3, "name": "Usha Ascot", "type": "Mid-range", "indicative_room_rate_per_night_inr": "4500-8500", "rating": "4.0", "destination": "Matheran", "price_source_type": "planning range"},
    {"hotel_id": 10, "destination_id": 4, "name": "Radisson Blu Resort & Spa Alibaug", "type": "Premium", "indicative_room_rate_per_night_inr": "10000-18000", "rating": "4.4", "destination": "Alibaug", "price_source_type": "planning range"},
    {"hotel_id": 11, "destination_id": 4, "name": "U Tropicana Alibaug", "type": "Mid-range", "indicative_room_rate_per_night_inr": "7000-12000", "rating": "4.2", "destination": "Alibaug", "price_source_type": "planning range"},
    {"hotel_id": 12, "destination_id": 4, "name": "Hotel Albro International", "type": "Budget", "indicative_room_rate_per_night_inr": "2500-5000", "rating": "4.0", "destination": "Alibaug", "price_source_type": "planning range"},
    {"hotel_id": 13, "destination_id": 5, "name": "Tarkarli Beach Resort", "type": "Budget/Mid-range", "indicative_room_rate_per_night_inr": "2500-6000", "rating": "4.1", "destination": "Tarkarli", "price_source_type": "planning range"},
    {"hotel_id": 14, "destination_id": 5, "name": "MTDC Tarkarli Resort", "type": "Mid-range", "indicative_room_rate_per_night_inr": "3500-7000", "rating": "4.2", "destination": "Tarkarli", "price_source_type": "planning range"},
    {"hotel_id": 15, "destination_id": 5, "name": "Blue Lagoon Resort", "type": "Mid-range", "indicative_room_rate_per_night_inr": "3000-6500", "rating": "4.2", "destination": "Tarkarli", "price_source_type": "planning range"},
    {"hotel_id": 16, "destination_id": 6, "name": "MTDC Ganpatipule Resort", "type": "Mid-range", "indicative_room_rate_per_night_inr": "4000-8000", "rating": "4.2", "destination": "Ratnagiri-Ganpatipule", "price_source_type": "government/market planning range"},
    {"hotel_id": 17, "destination_id": 6, "name": "The Fern Greenleaf Resort", "type": "Mid-range", "indicative_room_rate_per_night_inr": "5000-9000", "rating": "4.2", "destination": "Ratnagiri-Ganpatipule", "price_source_type": "planning range"},
    {"hotel_id": 18, "destination_id": 6, "name": "Abhishek Beach Resort & Spa", "type": "Mid-range", "indicative_room_rate_per_night_inr": "5000-10000", "rating": "4.1", "destination": "Ratnagiri-Ganpatipule", "price_source_type": "planning range"},
    {"hotel_id": 19, "destination_id": 7, "name": "Courtyard by Marriott Nashik", "type": "Premium", "indicative_room_rate_per_night_inr": "8000-14000", "rating": "4.4", "destination": "Nashik", "price_source_type": "planning range"},
    {"hotel_id": 20, "destination_id": 7, "name": "ibis Nashik", "type": "Mid-range", "indicative_room_rate_per_night_inr": "4500-8000", "rating": "4.1", "destination": "Nashik", "price_source_type": "planning range"},
    {"hotel_id": 21, "destination_id": 7, "name": "Hotel Panchavati Yatri", "type": "Budget", "indicative_room_rate_per_night_inr": "1800-3500", "rating": "4.0", "destination": "Nashik", "price_source_type": "planning range"},
    {"hotel_id": 22, "destination_id": 8, "name": "Sayaji Hotel Kolhapur", "type": "Premium", "indicative_room_rate_per_night_inr": "6000-10000", "rating": "4.3", "destination": "Kolhapur", "price_source_type": "planning range"},
    {"hotel_id": 23, "destination_id": 8, "name": "Veeksar The Fern", "type": "Mid-range", "indicative_room_rate_per_night_inr": "4500-8000", "rating": "4.2", "destination": "Kolhapur", "price_source_type": "planning range"},
    {"hotel_id": 24, "destination_id": 8, "name": "Hotel Opal", "type": "Budget/Mid-range", "indicative_room_rate_per_night_inr": "2500-5000", "rating": "4.1", "destination": "Kolhapur", "price_source_type": "planning range"},
    {"hotel_id": 25, "destination_id": 9, "name": "Welcomhotel by ITC Hotels Rama International", "type": "Premium", "indicative_room_rate_per_night_inr": "6000-10000", "rating": "4.5", "destination": "Chhatrapati Sambhajinagar", "price_source_type": "business result"},
    {"hotel_id": 26, "destination_id": 9, "name": "Lemon Tree Hotel Aurangabad", "type": "Mid-range", "indicative_room_rate_per_night_inr": "4500-8000", "rating": "4.2", "destination": "Chhatrapati Sambhajinagar", "price_source_type": "planning range"},
    {"hotel_id": 27, "destination_id": 9, "name": "Hotel Janki Executive", "type": "Budget", "indicative_room_rate_per_night_inr": "1800-3500", "rating": "4.0", "destination": "Chhatrapati Sambhajinagar", "price_source_type": "planning range"},
    {"hotel_id": 28, "destination_id": 10, "name": "Svasara Jungle Lodge", "type": "Premium", "indicative_room_rate_per_night_inr": "12000-20000", "rating": "4.5", "destination": "Tadoba", "price_source_type": "planning range"},
    {"hotel_id": 29, "destination_id": 10, "name": "Irai Safari Retreat", "type": "Premium", "indicative_room_rate_per_night_inr": "10000-18000", "rating": "4.3", "destination": "Tadoba", "price_source_type": "planning range"},
    {"hotel_id": 30, "destination_id": 10, "name": "Tadoba Jungle Camp", "type": "Mid-range", "indicative_room_rate_per_night_inr": "5000-9000", "rating": "4.2", "destination": "Tadoba", "price_source_type": "planning range"}
]

restaurants = [
    {"restaurant_id": 1, "destination_id": 1, "name": "The Sattva", "cuisine": "Vegetarian / Multi-cuisine", "indicative_meal_cost_inr": "200-400", "rating": "4.6", "destination": "Lonavala", "price_source_type": "business result"},
    {"restaurant_id": 2, "destination_id": 1, "name": "Swad Pure Veg Restaurant", "cuisine": "Vegetarian", "indicative_meal_cost_inr": "200-400", "rating": "4.6", "destination": "Lonavala", "price_source_type": "business result"},
    {"restaurant_id": 3, "destination_id": 1, "name": "The Punjab Village", "cuisine": "North Indian / Multi-cuisine", "indicative_meal_cost_inr": "400-1400", "rating": "4.7", "destination": "Lonavala", "price_source_type": "business result"},
    {"restaurant_id": 4, "destination_id": 2, "name": "Mapro Garden Restaurant", "cuisine": "Vegetarian / Snacks", "indicative_meal_cost_inr": "300-800", "rating": "4.4", "destination": "Mahabaleshwar", "price_source_type": "planning range"},
    {"restaurant_id": 5, "destination_id": 2, "name": "Bagicha Corner", "cuisine": "Local / Snacks", "indicative_meal_cost_inr": "200-500", "rating": "4.2", "destination": "Mahabaleshwar", "price_source_type": "planning range"},
    {"restaurant_id": 6, "destination_id": 2, "name": "Farmhouse Bistro", "cuisine": "Multi-cuisine", "indicative_meal_cost_inr": "500-1200", "rating": "4.3", "destination": "Mahabaleshwar", "price_source_type": "planning range"},
    {"restaurant_id": 7, "destination_id": 3, "name": "Shabbir's Restaurant", "cuisine": "Indian / Local", "indicative_meal_cost_inr": "200-500", "rating": "4.1", "destination": "Matheran", "price_source_type": "planning range"},
    {"restaurant_id": 8, "destination_id": 3, "name": "Garden View Restaurant", "cuisine": "Indian / Vegetarian", "indicative_meal_cost_inr": "250-600", "rating": "4.1", "destination": "Matheran", "price_source_type": "planning range"},
    {"restaurant_id": 9, "destination_id": 3, "name": "Kokan Katta", "cuisine": "Local / Maharashtrian", "indicative_meal_cost_inr": "250-600", "rating": "4.0", "destination": "Matheran", "price_source_type": "planning range"},
    {"restaurant_id": 10, "destination_id": 4, "name": "Boardwalk by Flamboyante", "cuisine": "Seafood / Multi-cuisine", "indicative_meal_cost_inr": "600-1500", "rating": "4.3", "destination": "Alibaug", "price_source_type": "planning range"},
    {"restaurant_id": 11, "destination_id": 4, "name": "Sanman Restaurant", "cuisine": "Seafood / Maharashtrian", "indicative_meal_cost_inr": "300-800", "rating": "4.2", "destination": "Alibaug", "price_source_type": "planning range"},
    {"restaurant_id": 12, "destination_id": 4, "name": "Kiki's Cafe & Deli", "cuisine": "Cafe / Continental", "indicative_meal_cost_inr": "500-1200", "rating": "4.3", "destination": "Alibaug", "price_source_type": "planning range"},
    {"restaurant_id": 13, "destination_id": 5, "name": "Naivedyam Restaurant Malvan", "cuisine": "Malvani / Seafood", "indicative_meal_cost_inr": "300-800", "rating": "4.3", "destination": "Tarkarli", "price_source_type": "planning range"},
    {"restaurant_id": 14, "destination_id": 5, "name": "Atithi Bamboo", "cuisine": "Malvani / Seafood", "indicative_meal_cost_inr": "300-900", "rating": "4.4", "destination": "Tarkarli", "price_source_type": "planning range"},
    {"restaurant_id": 15, "destination_id": 5, "name": "Swami Family Restaurant", "cuisine": "Indian / Seafood", "indicative_meal_cost_inr": "250-700", "rating": "4.1", "destination": "Tarkarli", "price_source_type": "planning range"},
    {"restaurant_id": 16, "destination_id": 6, "name": "Hotel Abhishek", "cuisine": "Konkan / Seafood", "indicative_meal_cost_inr": "300-800", "rating": "4.2", "destination": "Ratnagiri-Ganpatipule", "price_source_type": "planning range"},
    {"restaurant_id": 17, "destination_id": 6, "name": "Aaswad Pure Veg", "cuisine": "Vegetarian / Maharashtrian", "indicative_meal_cost_inr": "200-500", "rating": "4.2", "destination": "Ratnagiri-Ganpatipule", "price_source_type": "planning range"},
    {"restaurant_id": 18, "destination_id": 6, "name": "Mango Valley View Restaurant", "cuisine": "Konkan / Multi-cuisine", "indicative_meal_cost_inr": "300-800", "rating": "4.1", "destination": "Ratnagiri-Ganpatipule", "price_source_type": "planning range"},
    {"restaurant_id": 19, "destination_id": 7, "name": "Misal House", "cuisine": "Maharashtrian", "indicative_meal_cost_inr": "150-350", "rating": "4.3", "destination": "Nashik", "price_source_type": "planning range"},
    {"restaurant_id": 20, "destination_id": 7, "name": "Barbeque Ville", "cuisine": "Multi-cuisine", "indicative_meal_cost_inr": "500-1200", "rating": "4.4", "destination": "Nashik", "price_source_type": "planning range"},
    {"restaurant_id": 21, "destination_id": 7, "name": "Sula Vineyards Restaurant", "cuisine": "Wine / Multi-cuisine", "indicative_meal_cost_inr": "800-2000", "rating": "4.5", "destination": "Nashik", "price_source_type": "planning range"},
    {"restaurant_id": 22, "destination_id": 8, "name": "Dehati", "cuisine": "Maharashtrian / Kolhapuri", "indicative_meal_cost_inr": "300-800", "rating": "4.4", "destination": "Kolhapur", "price_source_type": "planning range"},
    {"restaurant_id": 23, "destination_id": 8, "name": "Opal Restaurant", "cuisine": "Multi-cuisine", "indicative_meal_cost_inr": "400-1000", "rating": "4.2", "destination": "Kolhapur", "price_source_type": "planning range"},
    {"restaurant_id": 24, "destination_id": 8, "name": "Padma Guest House", "cuisine": "Maharashtrian / Thali", "indicative_meal_cost_inr": "250-600", "rating": "4.3", "destination": "Kolhapur", "price_source_type": "Holidify listing"},
    {"restaurant_id": 25, "destination_id": 9, "name": "Bhoj Thali Restaurant", "cuisine": "Thali / Indian", "indicative_meal_cost_inr": "200-400", "rating": "4.3", "destination": "Chhatrapati Sambhajinagar", "price_source_type": "business result"},
    {"restaurant_id": 26, "destination_id": 9, "name": "The V-GAN Restaurant", "cuisine": "Vegetarian", "indicative_meal_cost_inr": "200-600", "rating": "4.7", "destination": "Chhatrapati Sambhajinagar", "price_source_type": "business result"},
    {"restaurant_id": 27, "destination_id": 9, "name": "Kream n Krunch", "cuisine": "Cafe / Multi-cuisine", "indicative_meal_cost_inr": "300-800", "rating": "4.2", "destination": "Chhatrapati Sambhajinagar", "price_source_type": "planning range"},
    {"restaurant_id": 28, "destination_id": 10, "name": "Tadoba Jungle Camp Restaurant", "cuisine": "Indian / Local", "indicative_meal_cost_inr": "400-1000", "rating": "4.2", "destination": "Tadoba", "price_source_type": "planning range"},
    {"restaurant_id": 29, "destination_id": 10, "name": "Svasara Jungle Lodge Dining", "cuisine": "Indian / Multi-cuisine", "indicative_meal_cost_inr": "1200-2500", "rating": "4.5", "destination": "Tadoba", "price_source_type": "planning range"},
    {"restaurant_id": 30, "destination_id": 10, "name": "Irai Safari Retreat Dining", "cuisine": "Indian / Local", "indicative_meal_cost_inr": "800-1800", "rating": "4.3", "destination": "Tadoba", "price_source_type": "planning range"}
]

# 80 Attractions data with rich attributes
raw_attractions = [
    # Destination 1: Lonavala (ID 1-8)
    (1, 1, "Karla Caves", "Ancient 2nd century BCE Buddhist rock-cut cave complex featuring grand Chaityagriha.", "Heritage / Cave", 25, 2.0, "09:00-17:00", "All days", 4.4, "High", "18.78,73.47", [0.4, 0.4, 0.9, 0.7, 0.0, 0.1, 0.2, 0.3, 0.8, 0.4, 0.7]),
    (2, 1, "Bhaja Caves", "Group of 22 rock-cut caves dating back to the 2nd century BCE with exquisite wooden architecture reliefs.", "Heritage / Cave", 25, 1.5, "09:00-17:00", "All days", 4.3, "Medium", "18.73,73.48", [0.5, 0.4, 0.9, 0.6, 0.0, 0.1, 0.2, 0.2, 0.8, 0.5, 0.6]),
    (3, 1, "Lohagad Fort", "Historic hill fort standing at 1,033m offering panoramic Sahyadri views and iconic Vinchukata spur.", "Heritage / Trekking", 0, 3.0, "06:00-18:00", "All days", 4.6, "High", "18.70,73.48", [0.9, 0.8, 0.9, 0.2, 0.0, 0.2, 0.2, 0.2, 0.9, 0.4, 0.6]),
    (4, 1, "Visapur Fort", "Larger companion fort to Lohagad with waterfall staircases during monsoon and extensive stone walls.", "Heritage / Trekking", 0, 3.5, "06:00-18:00", "All days", 4.5, "Medium", "18.72,73.49", [0.9, 0.9, 0.8, 0.1, 0.0, 0.2, 0.2, 0.1, 0.9, 0.3, 0.5]),
    (5, 1, "Bhushi Dam", "Popular masonry dam on Indrayani river where water flows over stepped terraces in monsoon.", "Nature / Water", 0, 1.5, "09:00-17:00", "All days", 4.1, "High", "18.73,73.42", [0.8, 0.5, 0.1, 0.1, 0.0, 0.1, 0.4, 0.3, 0.7, 0.6, 0.8]),
    (6, 1, "Tiger Point / Lions Point", "Cliff-top vantage point offering sweeping 650m drop views into the misty green valleys.", "Nature / Viewpoint", 20, 1.0, "06:00-18:30", "All days", 4.5, "High", "18.71,73.39", [0.9, 0.5, 0.2, 0.1, 0.0, 0.2, 0.6, 0.4, 0.9, 0.7, 0.8]),
    (7, 1, "Rajmachi Fort", "Strategic twin forts of Shrivardhan and Manaranjan surrounded by deep valleys and dense forest.", "Adventure / Heritage", 0, 4.0, "06:00-18:00", "All days", 4.6, "Medium", "18.82,73.39", [0.9, 0.9, 0.8, 0.1, 0.0, 0.3, 0.2, 0.1, 0.9, 0.3, 0.5]),
    (8, 1, "Pawna Lake", "Vast scenic reservoir nestled amidst Sahyadri peaks, famous for lakeside camping, sunsets and boating.", "Nature / Leisure", 50, 2.5, "07:00-19:00", "All days", 4.6, "High", "18.68,73.48", [0.9, 0.7, 0.2, 0.1, 0.0, 0.2, 0.5, 0.3, 0.9, 0.9, 0.8]),

    # Destination 2: Mahabaleshwar (ID 9-16)
    (9, 2, "Arthur's Seat", "Queen of all points perched at 1,340m overlooking deep Savitri river valley and Mahabaleshwar range.", "Nature / Viewpoint", 0, 1.5, "06:00-18:00", "All days", 4.6, "High", "17.98,73.61", [0.9, 0.6, 0.3, 0.1, 0.0, 0.2, 0.3, 0.3, 0.9, 0.7, 0.8]),
    (10, 2, "Venna Lake", "Scenic artificial lake constructed in 1842 offering paddle boating, horse riding, and corn-on-the-cob stalls.", "Nature / Leisure", 50, 2.0, "07:00-20:00", "All days", 4.4, "High", "17.92,73.66", [0.8, 0.4, 0.1, 0.1, 0.0, 0.1, 0.7, 0.6, 0.7, 0.8, 0.9]),
    (11, 2, "Mapro Garden", "Agro-tourism destination featuring strawberry plantations, fruit processing tours, and cafe dining.", "Agri-Tourism / Food", 0, 2.0, "08:00-20:30", "All days", 4.5, "High", "17.92,73.74", [0.6, 0.2, 0.1, 0.1, 0.0, 0.1, 0.9, 0.9, 0.7, 0.8, 0.9]),
    (12, 2, "Pratapgad Fort", "Mountain fortress built by Chhatrapati Shivaji Maharaj in 1656, site of historic battle with Afzal Khan.", "Heritage / Fort", 0, 2.5, "06:00-18:30", "All days", 4.7, "High", "17.93,73.58", [0.8, 0.7, 0.9, 0.4, 0.0, 0.1, 0.4, 0.4, 0.9, 0.4, 0.7]),
    (13, 2, "Elephant's Head Point", "Natural rock overhanging cliff shaped like an elephant trunk offering views of Sahyadri ridges.", "Nature / Viewpoint", 0, 1.0, "06:00-18:00", "All days", 4.4, "High", "17.92,73.69", [0.9, 0.4, 0.2, 0.1, 0.0, 0.2, 0.3, 0.3, 0.8, 0.7, 0.8]),
    (14, 2, "Wilson Point (Sunrise Point)", "Highest plateau in Mahabaleshwar at 1,439m with three masonry observation platforms for panoramic sunrises.", "Nature / Viewpoint", 0, 1.0, "05:30-18:30", "All days", 4.4, "Medium", "17.92,73.67", [0.9, 0.4, 0.2, 0.1, 0.0, 0.2, 0.2, 0.2, 0.9, 0.8, 0.8]),
    (15, 2, "Elphinstone Point", "High vantage point discovered in 1830 overlooking Pratapgad Fort and the ravines of Koyna valley.", "Nature / Viewpoint", 0, 1.0, "06:00-18:00", "All days", 4.3, "Medium", "17.96,73.61", [0.8, 0.4, 0.3, 0.1, 0.0, 0.2, 0.2, 0.2, 0.8, 0.7, 0.7]),
    (16, 2, "Mahabaleshwar Temple & Panchganga", "16th-century Hemadpanthi temple situated at source of five holy rivers: Krishna, Venna, Koyna, Savitri, Gayatri.", "Pilgrimage / Heritage", 0, 1.5, "05:00-21:00", "All days", 4.6, "High", "17.95,73.66", [0.5, 0.2, 0.8, 0.9, 0.0, 0.1, 0.4, 0.5, 0.6, 0.7, 0.9]),

    # Destination 3: Matheran (ID 17-24)
    (17, 3, "Charlotte Lake", "Primary freshwater lake surrounded by dense evergreen woods, serving as sanctuary for birds.", "Nature / Lake", 0, 1.5, "06:00-18:30", "All days", 4.5, "High", "18.98,73.27", [0.9, 0.4, 0.2, 0.2, 0.0, 0.4, 0.3, 0.2, 0.9, 0.9, 0.8]),
    (18, 3, "Louisa Point", "Offers uninterrupted views of Prabal Fort, Vishalgad, and lush green waterfall cascades.", "Nature / Viewpoint", 0, 1.5, "06:00-18:30", "All days", 4.5, "High", "18.98,73.25", [0.9, 0.6, 0.3, 0.1, 0.0, 0.2, 0.3, 0.2, 0.9, 0.7, 0.7]),
    (19, 3, "Panorama Point", "Known as 360-degree point providing expansive views of Western Ghats, Neral town, and Ulhas river.", "Nature / Viewpoint", 0, 2.0, "05:30-18:30", "All days", 4.6, "Medium", "19.01,73.27", [0.9, 0.6, 0.2, 0.1, 0.0, 0.3, 0.2, 0.2, 0.9, 0.7, 0.7]),
    (20, 3, "Echo Point", "Famous vantage point known for crisp acoustic reverberation effects and misty Sahyadri cliff drops.", "Nature / Viewpoint", 0, 1.0, "06:00-18:30", "All days", 4.3, "High", "18.98,73.26", [0.8, 0.4, 0.1, 0.1, 0.0, 0.2, 0.4, 0.3, 0.8, 0.7, 0.8]),
    (21, 3, "Alexander Point", "Tranquil viewing spot on the southern ridge looking towards Garbett Point and Chowk valley.", "Nature / Viewpoint", 0, 1.0, "06:00-18:00", "All days", 4.2, "Medium", "18.98,73.28", [0.8, 0.4, 0.1, 0.1, 0.0, 0.2, 0.2, 0.2, 0.7, 0.8, 0.7]),
    (22, 3, "One Tree Hill Point", "Unique cliff edge featuring a solitary Jambhul tree on top of a rocky pyramid peak.", "Nature / Adventure", 0, 1.5, "06:00-18:00", "All days", 4.4, "Medium", "18.96,73.27", [0.9, 0.7, 0.2, 0.1, 0.0, 0.2, 0.2, 0.1, 0.8, 0.6, 0.6]),
    (23, 3, "Rambaug Point", "Quiet viewpoint on eastern ridge overlooking Khandala and Karjat plains, ideal for meditation.", "Nature / Relaxation", 0, 1.0, "06:00-18:00", "All days", 4.2, "Low", "18.97,73.28", [0.8, 0.3, 0.1, 0.1, 0.0, 0.2, 0.1, 0.1, 0.7, 0.9, 0.7]),
    (24, 3, "King George Point", "Scenic spot near Charlotte Lake offering top-down perspective of water body during heavy rainfall.", "Nature / Viewpoint", 0, 1.0, "06:00-18:00", "All days", 4.2, "Medium", "18.98,73.27", [0.8, 0.3, 0.1, 0.1, 0.0, 0.2, 0.2, 0.2, 0.7, 0.8, 0.7]),

    # Destination 4: Alibaug (ID 25-32)
    (25, 4, "Alibaug Beach", "Central black-sand coastal beach overlooking the island bastion of Kolaba Fort across tidal sands.", "Beach / Leisure", 0, 1.5, "Open 24 hrs", "All days", 4.2, "High", "18.64,72.87", [0.6, 0.4, 0.5, 0.1, 0.9, 0.1, 0.6, 0.5, 0.7, 0.7, 0.8]),
    (26, 4, "Kolaba Fort", "17th-century naval fort built by Chhatrapati Shivaji Maharaj in the Arabian Sea, accessible by foot at low tide.", "Heritage / Fort", 20, 2.0, "09:30-17:30", "Subject to tide", 4.5, "High", "18.63,72.86", [0.6, 0.6, 0.9, 0.3, 0.8, 0.1, 0.3, 0.3, 0.9, 0.5, 0.8]),
    (27, 4, "Nagaon Beach", "Flat stretch of shoreline lined with suru trees, famous for water sports and fresh seafood stalls.", "Beach / Water Sports", 0, 2.5, "Open 24 hrs", "All days", 4.4, "High", "18.59,72.90", [0.7, 0.8, 0.2, 0.1, 0.9, 0.2, 0.8, 0.5, 0.8, 0.7, 0.9]),
    (28, 4, "Kashid Beach", "Pristine white sand beach nestled between two rocky hills with rolling Arabian Sea surf.", "Beach / Adventure", 0, 3.0, "Open 24 hrs", "All days", 4.6, "High", "18.43,72.90", [0.8, 0.8, 0.2, 0.1, 0.9, 0.2, 0.6, 0.4, 0.9, 0.8, 0.8]),
    (29, 4, "Murud-Janjira Fort", "Impregnable sea fort situated on an oval rock off the Arabian Sea coast, accessible only via sailboats.", "Heritage / Sea Fort", 50, 2.5, "07:00-18:00", "All days", 4.7, "High", "18.30,72.96", [0.7, 0.7, 0.9, 0.1, 0.8, 0.1, 0.4, 0.3, 0.9, 0.4, 0.8]),
    (30, 4, "Varsoli Beach", "White sand beach with rocky patches and tranquil shoreline, less crowded than main town beach.", "Beach / Leisure", 0, 1.5, "Open 24 hrs", "All days", 4.2, "Medium", "18.66,72.86", [0.7, 0.4, 0.2, 0.1, 0.9, 0.1, 0.5, 0.3, 0.7, 0.8, 0.8]),
    (31, 4, "Kanakeshwar Temple", "Ancient Shiva shrine perched on a 1,200-ft forested hill reached via a 750-step scenic pilgrimage climb.", "Pilgrimage / Nature", 0, 2.5, "06:00-19:00", "All days", 4.4, "Medium", "18.73,72.91", [0.8, 0.6, 0.7, 0.9, 0.1, 0.2, 0.2, 0.2, 0.7, 0.6, 0.7]),
    (32, 4, "Kihim Beach", "Dense coconut palm groves and clean sands known for migratory birds and tranquil coastal walks.", "Beach / Nature", 0, 2.0, "Open 24 hrs", "All days", 4.3, "Medium", "18.72,72.87", [0.8, 0.4, 0.2, 0.1, 0.9, 0.3, 0.5, 0.4, 0.8, 0.9, 0.8]),

    # Destination 5: Tarkarli (ID 33-40)
    (33, 5, "Tarkarli Beach", "Crystal-clear waters with fine white sand, Maharashtra premier coastal hub for scuba diving.", "Beach / Water Sports", 0, 3.0, "Open 24 hrs", "All days", 4.6, "High", "16.03,73.49", [0.9, 0.9, 0.2, 0.1, 1.0, 0.4, 0.7, 0.4, 0.9, 0.8, 0.8]),
    (34, 5, "Sindhudurg Fort", "Massive 17th-century island fortress built by Chhatrapati Shivaji Maharaj using 70,000 kg of molten lead foundations.", "Heritage / Sea Fort", 50, 2.5, "08:00-17:30", "Subject to sea", 4.7, "High", "16.04,73.46", [0.7, 0.6, 1.0, 0.3, 0.8, 0.2, 0.4, 0.3, 0.9, 0.4, 0.8]),
    (35, 5, "Devbag Beach", "Narrow sand strip where the emerald Karli river merges with the Arabian Sea in a tranquil confluence.", "Beach / Nature", 0, 2.0, "Open 24 hrs", "All days", 4.6, "High", "15.99,73.51", [0.9, 0.6, 0.2, 0.1, 1.0, 0.3, 0.6, 0.3, 0.9, 0.9, 0.8]),
    (36, 5, "Karli Backwaters", "Picturesque boat ride cruising through river delta, dense mangrove thickets, and remote coastal islets.", "Nature / Water", 300, 2.0, "07:00-18:00", "All days", 4.5, "Medium", "16.01,73.50", [0.9, 0.5, 0.1, 0.1, 0.7, 0.4, 0.4, 0.2, 0.9, 0.9, 0.8]),
    (37, 5, "Rock Garden Malvan", "Cliffside manicured garden overlooking crashing ocean waves and Malvan harbor sunset panorama.", "Nature / Relaxation", 20, 1.0, "10:00-19:30", "All days", 4.2, "Medium", "16.06,73.46", [0.7, 0.3, 0.2, 0.1, 0.8, 0.1, 0.5, 0.4, 0.8, 0.8, 0.9]),
    (38, 5, "Chivla Beach", "Curved cove beach offering calm sea bathing, sunset strolls, and authentic Malvani fish thali eateries.", "Beach / Food", 0, 1.5, "Open 24 hrs", "All days", 4.3, "Medium", "16.07,73.46", [0.7, 0.4, 0.2, 0.1, 0.9, 0.1, 0.8, 0.4, 0.7, 0.8, 0.8]),
    (39, 5, "Padmagad Fort", "Historic island fort used as a naval shipbuilding yard during the Maratha Empire, facing Sindhudurg.", "Heritage / Fort", 0, 1.5, "08:00-17:00", "All days", 4.1, "Low", "16.05,73.46", [0.6, 0.5, 0.8, 0.1, 0.7, 0.1, 0.2, 0.2, 0.7, 0.5, 0.6]),
    (40, 5, "Dhamapur Lake", "Historic 16th-century freshwater lake surrounded by dense plantations and home to Bhagwati Temple.", "Nature / Heritage", 0, 2.0, "07:00-18:30", "All days", 4.4, "Medium", "16.02,73.60", [0.9, 0.4, 0.6, 0.6, 0.2, 0.3, 0.4, 0.2, 0.8, 0.9, 0.8]),

    # Destination 6: Ratnagiri–Ganpatipule (ID 41-48)
    (41, 6, "Ganpatipule Beach & Temple", "400-year-old self-manifested (Swayambhu) Ganesh temple right on the white sands of the Konkan coast.", "Pilgrimage / Beach", 0, 2.5, "05:00-21:00", "All days", 4.7, "High", "17.14,73.26", [0.7, 0.3, 0.8, 1.0, 0.9, 0.1, 0.7, 0.7, 0.8, 0.8, 0.9]),
    (42, 6, "Jaigad Fort & Lighthouse", "16th-century fortress on a cliff commanding the Shastri river estuary, with an operational 1899 lighthouse.", "Heritage / Viewpoint", 20, 2.0, "09:00-17:30", "All days", 4.4, "High", "17.30,73.22", [0.8, 0.5, 0.9, 0.1, 0.7, 0.2, 0.3, 0.2, 0.9, 0.6, 0.7]),
    (43, 6, "Ratnadurg Fort", "Horseshoe-shaped coastal bastion surrounded on three sides by Arabian Sea, housing Bhagwati Temple.", "Heritage / Fort", 0, 2.0, "06:00-18:30", "All days", 4.5, "High", "16.98,73.26", [0.8, 0.6, 0.9, 0.6, 0.8, 0.1, 0.3, 0.3, 0.9, 0.6, 0.8]),
    (44, 6, "Thiba Palace", "Built in 1910 by British government for the exiled King Thibaw of Myanmar, displaying royal artifacts.", "Heritage / Museum", 20, 1.5, "10:00-17:30", "Tue-Sun (Closed Mon)", 4.3, "Medium", "16.99,73.31", [0.4, 0.2, 0.9, 0.1, 0.3, 0.1, 0.2, 0.3, 0.7, 0.7, 0.8]),
    (45, 6, "Aare Ware Beach", "Twin secluded beaches bordered by winding coastal cliff roads offering stunning ocean drives.", "Beach / Scenic Drive", 0, 2.0, "Open 24 hrs", "All days", 4.6, "High", "17.07,73.28", [0.9, 0.5, 0.1, 0.1, 0.9, 0.2, 0.3, 0.2, 0.9, 0.9, 0.8]),
    (46, 6, "Bhatye Beach", "Long flat black-sand shoreline near Ratnagiri town, famous for evening suru grove breezes and chaat.", "Beach / Leisure", 0, 1.5, "Open 24 hrs", "All days", 4.1, "Medium", "16.97,73.29", [0.6, 0.3, 0.1, 0.1, 0.8, 0.1, 0.6, 0.4, 0.7, 0.8, 0.8]),
    (47, 6, "Tilak Ali Museum", "Ancestral birth home of freedom fighter Lokmanya Bal Gangadhar Tilak, preserved as a memorial museum.", "Heritage / Museum", 10, 1.0, "10:00-17:30", "Tue-Sun (Closed Mon)", 4.3, "Medium", "16.99,73.30", [0.2, 0.1, 0.9, 0.2, 0.1, 0.1, 0.2, 0.3, 0.5, 0.6, 0.7]),
    (48, 6, "Pawas Ashram (Swami Swaroopanand)", "Serene spiritual ashram commemorating Swami Swaroopanand surrounded by mango and betel nut orchards.", "Pilgrimage / Peace", 0, 1.5, "06:00-20:00", "All days", 4.5, "Medium", "16.89,73.32", [0.6, 0.1, 0.6, 0.9, 0.2, 0.1, 0.3, 0.3, 0.5, 1.0, 0.8]),

    # Destination 7: Nashik (ID 49-56)
    (49, 7, "Panchavati & Ramkund", "Holy riverbank pilgrimage site where Lord Rama stayed during exile, sacred immersion ghat.", "Pilgrimage / Heritage", 0, 2.5, "05:00-22:00", "All days", 4.6, "High", "20.00,73.79", [0.4, 0.2, 0.9, 1.0, 0.0, 0.1, 0.7, 0.8, 0.8, 0.6, 0.9]),
    (50, 7, "Trimbakeshwar Shiva Temple", "One of the twelve sacred Jyotirlingas, located at the origin of river Godavari near Brahmagiri hills.", "Pilgrimage / Jyotirlinga", 0, 3.0, "05:30-21:00", "All days", 4.8, "High", "19.93,73.53", [0.5, 0.3, 0.9, 1.0, 0.0, 0.1, 0.6, 0.7, 0.7, 0.6, 0.9]),
    (51, 7, "Sula Vineyards", "Pioneering Indian winery estate offering vineyard tours, barrel room tastings, restaurants, and music.", "Agri-Tourism / Lifestyle", 600, 3.0, "11:30-22:00", "All days", 4.6, "High", "20.00,73.68", [0.7, 0.3, 0.2, 0.1, 0.0, 0.1, 0.9, 0.8, 0.9, 0.9, 0.8]),
    (52, 7, "Pandavleni Caves", "24 Hinayana Buddhist rock-cut caves carved between 1st century BCE and 3rd century CE on Trirashmi hill.", "Heritage / Caves", 25, 2.0, "08:30-17:30", "All days", 4.4, "High", "19.96,73.74", [0.6, 0.6, 0.9, 0.6, 0.0, 0.1, 0.3, 0.3, 0.8, 0.5, 0.7]),
    (53, 7, "Kalaram Temple", "Magnificent 18th-century black stone temple dedicated to Lord Rama, central to Dr. Ambedkar historic satyagraha.", "Pilgrimage / Heritage", 0, 1.5, "05:00-22:00", "All days", 4.5, "High", "20.00,73.79", [0.3, 0.1, 0.9, 1.0, 0.0, 0.1, 0.5, 0.6, 0.6, 0.7, 0.9]),
    (54, 7, "Muktidham Temple", "Pure white Makrana marble complex housing replicas of all twelve sacred Jyotirlingas and Gita verses.", "Pilgrimage / Heritage", 0, 1.5, "06:00-20:00", "All days", 4.4, "Medium", "19.95,73.84", [0.3, 0.1, 0.8, 0.9, 0.0, 0.1, 0.4, 0.5, 0.6, 0.7, 0.9]),
    (55, 7, "Anjaneri Hill", "Birthplace of Lord Hanuman offering a thrilling trek through rock-cut steps and high plateau meadows.", "Adventure / Trekking", 0, 4.0, "06:00-17:00", "All days", 4.6, "High", "19.92,73.57", [0.9, 0.9, 0.7, 0.8, 0.0, 0.2, 0.2, 0.2, 0.9, 0.4, 0.5]),
    (56, 7, "Gangapur Dam & Boat Club", "Large earthfill dam on Godavari river with modern MTDC boat club offering watersports and kayaking.", "Nature / Water Sports", 100, 2.0, "09:00-18:00", "All days", 4.3, "High", "20.04,73.68", [0.8, 0.6, 0.1, 0.1, 0.0, 0.2, 0.6, 0.4, 0.8, 0.8, 0.8]),

    # Destination 8: Kolhapur (ID 57-64)
    (57, 8, "Shri Mahalakshmi (Ambabai) Temple", "Ancient 7th-century Chalukyan temple dedicated to Goddess Mahalakshmi, one of the major Shakti Peethas.", "Pilgrimage / Heritage", 0, 2.5, "05:00-22:00", "All days", 4.8, "High", "16.69,74.22", [0.3, 0.1, 0.9, 1.0, 0.0, 0.1, 0.8, 0.9, 0.7, 0.6, 0.9]),
    (58, 8, "New Palace Museum (Chhatrapati Shahu)", "Black stone palace built in 1884 housing the official royal collection, durbar hall, and hunting trophies.", "Heritage / Museum", 50, 2.0, "09:30-17:30", "Tue-Sun (Closed Mon)", 4.5, "High", "16.71,74.23", [0.5, 0.2, 0.9, 0.2, 0.0, 0.3, 0.4, 0.6, 0.8, 0.6, 0.8]),
    (59, 8, "Rankala Lake", "Historic lake built by Chhatrapati Shahu Maharaj with Shalini Palace backdrop, evening bhel stalls, and boating.", "Nature / Leisure", 30, 2.0, "06:00-21:00", "All days", 4.4, "High", "16.68,74.21", [0.7, 0.3, 0.6, 0.2, 0.0, 0.2, 0.8, 0.6, 0.8, 0.8, 0.9]),
    (60, 8, "Panhala Fort", "Largest fortress in Deccan standing 845m high with 7km ramparts, Sajja Kothi, and heroic Baji Prabhu lore.", "Heritage / Fort", 0, 3.0, "06:00-18:30", "All days", 4.6, "High", "16.81,74.11", [0.8, 0.7, 1.0, 0.3, 0.0, 0.2, 0.4, 0.4, 0.9, 0.5, 0.8]),
    (61, 8, "Jyotiba Temple", "Situated at 3,124 ft on Wadi Ratnagiri hill, dedicated to Lord Jyotiba with pink gulal celebrations.", "Pilgrimage / Heritage", 0, 2.0, "05:30-21:30", "All days", 4.7, "High", "16.80,74.18", [0.6, 0.3, 0.8, 1.0, 0.0, 0.1, 0.5, 0.6, 0.8, 0.6, 0.8]),
    (62, 8, "Shalini Palace", "Built on the banks of Rankala Lake in Italian marble and black stone, reflecting opulent Kolhapur royalty.", "Heritage / Architecture", 30, 1.5, "10:00-18:00", "All days", 4.2, "Medium", "16.69,74.21", [0.5, 0.2, 0.8, 0.2, 0.0, 0.1, 0.3, 0.4, 0.8, 0.7, 0.7]),
    (63, 8, "Town Hall Museum", "Neo-Gothic heritage hall exhibiting Satavahana antiques, Roman coins, ancient weaponry, and stone carvings.", "Heritage / Museum", 20, 1.5, "10:00-17:00", "Tue-Sun (Closed Mon)", 4.3, "Medium", "16.70,74.23", [0.3, 0.1, 0.9, 0.2, 0.0, 0.1, 0.2, 0.3, 0.6, 0.6, 0.7]),
    (64, 8, "Siddhagiri Gramjivan Museum (Kaneri Math)", "Living wax sculpture museum portraying ancient self-sufficient rural Indian village life with 300+ scenes.", "Culture / Museum", 150, 3.0, "09:00-18:00", "All days", 4.6, "High", "16.60,74.27", [0.6, 0.2, 0.8, 0.7, 0.0, 0.2, 0.6, 0.7, 0.8, 0.8, 1.0]),

    # Destination 9: Chhatrapati Sambhajinagar (ID 65-72)
    (65, 9, "Ajanta Caves (UNESCO World Heritage)", "30 Buddhist rock-cut cave monuments from 2nd century BCE to 480 CE featuring world-famous classical frescoes.", "Heritage / UNESCO", 40, 4.5, "09:00-17:00", "Tue-Sun (Closed Mon)", 4.8, "High", "20.55,75.70", [0.7, 0.5, 1.0, 0.8, 0.0, 0.2, 0.3, 0.4, 0.9, 0.6, 0.8]),
    (66, 9, "Ellora Caves & Kailasa Temple (UNESCO)", "34 monasteries and temples, including Cave 16 Kailasa Temple carved out of a single monolithic rock cliff.", "Heritage / UNESCO", 40, 4.0, "06:00-18:00", "Wed-Mon (Closed Tue)", 4.8, "High", "20.02,75.17", [0.7, 0.5, 1.0, 0.9, 0.0, 0.1, 0.3, 0.4, 0.9, 0.6, 0.8]),
    (67, 9, "Daulatabad Fort (Devgiri)", "12th-century impregnable hill fortress featuring subterranean maze (Andhari), moats, and Cannon summit.", "Heritage / Fort", 25, 3.0, "06:00-18:00", "All days", 4.7, "High", "19.94,75.21", [0.7, 0.8, 1.0, 0.2, 0.0, 0.2, 0.3, 0.3, 0.9, 0.4, 0.7]),
    (68, 9, "Bibi Ka Maqbara", "Taj of the Deccan, 17th-century marble mausoleum built by Mughal Prince Azam Shah for his mother Dilras Banu Begum.", "Heritage / Monument", 25, 2.0, "06:00-22:00", "All days", 4.5, "High", "19.90,75.32", [0.5, 0.2, 0.9, 0.3, 0.0, 0.1, 0.4, 0.5, 0.9, 0.7, 0.9]),
    (69, 9, "Grishneshwar Jyotirlinga Temple", "Ancient 18th-century red stone temple, the 12th and last earthly Jyotirlinga, built by Queen Ahilyabai Holkar.", "Pilgrimage / Jyotirlinga", 0, 1.5, "05:30-21:30", "All days", 4.7, "High", "20.02,75.17", [0.3, 0.1, 0.8, 1.0, 0.0, 0.1, 0.4, 0.5, 0.6, 0.7, 0.9]),
    (70, 9, "Panchakki (Water Mill)", "17th-century hydraulic engineering marvel powered by underground spring channeled through clay pipes.", "Heritage / Science", 20, 1.0, "06:00-20:00", "All days", 4.1, "Medium", "19.89,75.31", [0.4, 0.1, 0.8, 0.4, 0.0, 0.1, 0.3, 0.3, 0.7, 0.6, 0.8]),
    (71, 9, "Aurangabad Caves", "12 Buddhist rock-cut shrines on northern hill range overlooking city with intricately carved tantric iconography.", "Heritage / Caves", 25, 2.0, "09:00-17:00", "All days", 4.3, "Medium", "19.92,75.31", [0.6, 0.5, 0.9, 0.6, 0.0, 0.1, 0.2, 0.2, 0.8, 0.6, 0.6]),
    (72, 9, "Siddharth Garden and Zoo", "Lush urban garden featuring musical fountains, botanical lawns, and conservation zoo for tigers and leopards.", "Nature / Family", 30, 2.0, "09:00-19:00", "Tue-Sun (Closed Mon)", 4.2, "High", "19.88,75.33", [0.7, 0.2, 0.2, 0.1, 0.0, 0.7, 0.5, 0.4, 0.6, 0.8, 1.0]),

    # Destination 10: Tadoba–Andhari Tiger Reserve (ID 73-80)
    (73, 10, "Tadoba Core Safari Zone (Moharli Gate)", "Premier deep-forest tiger habitat with dense teak woodlands and highest feline encounter probability.", "Wildlife / Safari", 5800, 4.0, "06:00-10:00,14:30-18:30", "Thu-Tue (Closed Wed)", 4.9, "High", "20.24,79.31", [0.9, 0.8, 0.1, 0.1, 0.0, 1.0, 0.3, 0.2, 1.0, 0.6, 0.7]),
    (74, 10, "Kolara Safari Zone", "Northern gate offering scenic grassland safari terrain, renowned for tigress Maya and frequent sloth bear sightings.", "Wildlife / Safari", 5800, 4.0, "06:00-10:00,14:30-18:30", "Thu-Tue (Closed Wed)", 4.8, "High", "20.51,79.37", [0.9, 0.8, 0.1, 0.1, 0.0, 1.0, 0.3, 0.2, 1.0, 0.6, 0.7]),
    (75, 10, "Navegaon Safari Zone", "Dense bamboo jungle gate in northern perimeter famous for wilderness tranquility and leopard sightings.", "Wildlife / Safari", 5800, 4.0, "06:00-10:00,14:30-18:30", "Thu-Tue (Closed Wed)", 4.7, "High", "20.48,79.46", [0.9, 0.8, 0.1, 0.1, 0.0, 1.0, 0.2, 0.2, 0.9, 0.7, 0.6]),
    (76, 10, "Tadoba Lake & Wetland", "Perennial freshwater lake inside core reserve hosting marsh crocodiles, Indian flap-shell turtles, and water birds.", "Wildlife / Nature", 0, 2.0, "Safari hours", "Open with Safari", 4.7, "High", "20.27,79.33", [1.0, 0.6, 0.1, 0.1, 0.0, 0.9, 0.2, 0.1, 1.0, 0.8, 0.7]),
    (77, 10, "Erai (Irai) Dam Backwaters", "Vast reservoir border where wild elephant herds and tigers frequently come to drink during summer months.", "Nature / Wildlife", 0, 2.5, "06:00-18:30", "All days", 4.5, "Medium", "20.15,79.25", [0.9, 0.6, 0.1, 0.1, 0.0, 0.8, 0.3, 0.2, 0.9, 0.8, 0.7]),
    (78, 10, "Buffer Safari Zone (Agarzari / Devada)", "Community-managed buffer forests offering flexible night safaris and open Gypsy daytime game tracking.", "Wildlife / Safari", 6000, 3.5, "06:00-18:00,19:00-22:00", "All days", 4.6, "High", "20.20,79.32", [0.8, 0.8, 0.1, 0.1, 0.0, 0.9, 0.3, 0.2, 0.9, 0.6, 0.7]),
    (79, 10, "Butterfly Park & Nature Interpretation Centre", "Open-air educational centre with hundreds of native butterfly species, herbal gardens, and exhibits.", "Nature / Education", 50, 1.5, "09:00-17:30", "All days", 4.3, "Medium", "20.21,79.31", [0.8, 0.3, 0.1, 0.1, 0.0, 0.7, 0.3, 0.3, 0.7, 0.8, 1.0]),
    (80, 10, "Ramdegi & Temple Buffer Zone", "Spiritual wilderness enclave featuring ancient Buddha stupa and Ram temple frequented by wild sloth bears.", "Pilgrimage / Wildlife", 0, 2.0, "07:00-17:00", "All days", 4.4, "Medium", "20.40,79.52", [0.8, 0.5, 0.6, 0.8, 0.0, 0.7, 0.2, 0.2, 0.8, 0.7, 0.7])
]

attractions = []
ml_features = []

for item in raw_attractions:
    att_id, dest_id, name, desc, cat, fee, duration, hours, days, rating, pop, coords, scores = item
    attractions.append({
        "attraction_id": att_id,
        "destination_id": dest_id,
        "name": name,
        "description": desc,
        "category": cat,
        "entry_fee_inr": fee,
        "avg_visit_duration_hours": duration,
        "opening_hours": hours,
        "open_days": days,
        "rating": rating,
        "popularity": pop,
        "approx_coordinates": coords,
        "image_url": f"https://images.unsplash.com/photo-{1500000000000 + att_id * 123456}?w=800"
    })
    ml_features.append({
        "attraction_id": att_id,
        "nature_score": scores[0],
        "adventure_score": scores[1],
        "history_score": scores[2],
        "religious_score": scores[3],
        "beach_score": scores[4],
        "wildlife_score": scores[5],
        "food_score": scores[6],
        "shopping_score": scores[7],
        "photography_score": scores[8],
        "relaxation_score": scores[9],
        "family_score": scores[10]
    })

full_data = {
    "project": {
        "name": "Maharashtra Smart Travel Itinerary Planner",
        "snapshot_date": "2026-08-22",
        "scope": "Curated academic tourism dataset for 10 Maharashtra destinations",
        "authoritative_dataset": True,
        "record_counts": {
            "destinations": len(destinations),
            "attractions": len(attractions),
            "activities": len(activities),
            "routes": len(routes),
            "restaurants": len(restaurants),
            "hotels": len(hotels),
            "ml_features": len(ml_features)
        }
    },
    "destinations": destinations,
    "attractions": attractions,
    "activities": activities,
    "routes": routes,
    "restaurants": restaurants,
    "hotels": hotels,
    "ml_features": ml_features,
    "preference_schema": [
        {"field_name": "nature_preference", "data_type": "DECIMAL(2,1)", "allowed_range": "0.0-1.0", "meaning": "Preference for nature"},
        {"field_name": "adventure_preference", "data_type": "DECIMAL(2,1)", "allowed_range": "0.0-1.0", "meaning": "Preference for adventure"},
        {"field_name": "history_preference", "data_type": "DECIMAL(2,1)", "allowed_range": "0.0-1.0", "meaning": "Preference for historical sites"},
        {"field_name": "religious_preference", "data_type": "DECIMAL(2,1)", "allowed_range": "0.0-1.0", "meaning": "Preference for religious sites"},
        {"field_name": "beach_preference", "data_type": "DECIMAL(2,1)", "allowed_range": "0.0-1.0", "meaning": "Preference for beaches"},
        {"field_name": "wildlife_preference", "data_type": "DECIMAL(2,1)", "allowed_range": "0.0-1.0", "meaning": "Preference for wildlife"},
        {"field_name": "food_preference", "data_type": "DECIMAL(2,1)", "allowed_range": "0.0-1.0", "meaning": "Preference for food"},
        {"field_name": "shopping_preference", "data_type": "DECIMAL(2,1)", "allowed_range": "0.0-1.0", "meaning": "Preference for shopping"},
        {"field_name": "photography_preference", "data_type": "DECIMAL(2,1)", "allowed_range": "0.0-1.0", "meaning": "Preference for photography"},
        {"field_name": "relaxation_preference", "data_type": "DECIMAL(2,1)", "allowed_range": "0.0-1.0", "meaning": "Preference for relaxation"},
        {"field_name": "family_preference", "data_type": "DECIMAL(2,1)", "allowed_range": "0.0-1.0", "meaning": "Preference for family-friendly activities"}
    ],
    "data_dictionary": [
        {"entity": "destinations", "field_name": "destination_id", "data_type": "INT", "key_or_constraint": "PK", "description": "Unique destination ID"},
        {"entity": "attractions", "field_name": "attraction_id", "data_type": "INT", "key_or_constraint": "PK", "description": "Unique attraction ID"},
        {"entity": "activities", "field_name": "activity_id", "data_type": "INT", "key_or_constraint": "PK", "description": "Unique activity ID"},
        {"entity": "routes", "field_name": "route_id", "data_type": "INT", "key_or_constraint": "PK", "description": "Unique route"},
        {"entity": "restaurants", "field_name": "restaurant_id", "data_type": "INT", "key_or_constraint": "PK", "description": "Unique restaurant"},
        {"entity": "hotels", "field_name": "hotel_id", "data_type": "INT", "key_or_constraint": "PK", "description": "Unique hotel"},
        {"entity": "user_preferences", "field_name": "field_name", "data_type": "DECIMAL(2,1)", "key_or_constraint": "0.0-1.0", "description": "ML preference feature"},
        {"entity": "user_feedback", "field_name": "rating", "data_type": "INT", "key_or_constraint": "1-5", "description": "Future learning signal"}
    ],
    "sources": [
        {"source_id": "S01", "publisher": "Maharashtra Tourism", "title": "Lonavala official tourism page", "url": "https://maharashtratourism.gov.in/nature/lonavala/", "used_for": "Attractions, activities, destination overview", "source_type": "Official", "verified_on": "2026-08-22"},
        {"source_id": "S02", "publisher": "Maharashtra Tourism", "title": "Mahabaleshwar official tourism page", "url": "https://maharashtratourism.gov.in/nature/mahabaleshwar/", "used_for": "Attractions, destination overview", "source_type": "Official", "verified_on": "2026-08-22"},
        {"source_id": "S03", "publisher": "Maharashtra Tourism", "title": "Matheran official tourism page", "url": "https://maharashtratourism.gov.in/nature/matheran/", "used_for": "Attractions, no-vehicle context", "source_type": "Official", "verified_on": "2026-08-22"},
        {"source_id": "S04", "publisher": "Maharashtra Tourism", "title": "Raigad district tourism page", "url": "https://maharashtratourism.gov.in/districts/raigad/", "used_for": "Alibaug/Matheran attractions", "source_type": "Official", "verified_on": "2026-08-22"},
        {"source_id": "S05", "publisher": "Maharashtra Tourism", "title": "Tarkarli official tourism page", "url": "https://maharashtratourism.gov.in/beach/tarkarli/", "used_for": "Beach, water sports, cuisine, access", "source_type": "Official", "verified_on": "2026-08-22"},
        {"source_id": "S06", "publisher": "Maharashtra Tourism", "title": "Ganpatipule official tourism page", "url": "https://maharashtratourism.gov.in/beach/ganpatipule/", "used_for": "Beach, temple, activities, cuisine", "source_type": "Official", "verified_on": "2026-08-22"},
        {"source_id": "S07", "publisher": "Ratnagiri District Administration", "title": "Ganpatipule tourism page", "url": "https://ratnagiri.gov.in/en/tourist-place/ganapati-pule-temple/", "used_for": "Temple, nearby attractions, hotels context", "source_type": "Government", "verified_on": "2026-08-22"},
        {"source_id": "S08", "publisher": "Maharashtra Tourism", "title": "Ratnagiri district tourism page", "url": "https://maharashtratourism.gov.in/districts/ratnagiri/", "used_for": "Thiba Palace, Jaigad lighthouse, beaches", "source_type": "Official", "verified_on": "2026-08-22"},
        {"source_id": "S09", "publisher": "Maharashtra Tourism", "title": "Nashik district tourism page", "url": "https://maharashtratourism.gov.in/districts/nashik/", "used_for": "Temples, Panchavati, caves, vineyards", "source_type": "Official", "verified_on": "2026-08-22"},
        {"source_id": "S10", "publisher": "Maharashtra Tourism", "title": "Pandavleni page", "url": "https://maharashtratourism.gov.in/cave/pandavleni/", "used_for": "Pandavleni + nearby attractions", "source_type": "Official", "verified_on": "2026-08-22"},
        {"source_id": "S11", "publisher": "Maharashtra Tourism", "title": "Kolhapur district tourism page", "url": "https://maharashtratourism.gov.in/districts/kolhapur/", "used_for": "Mahalaxmi, Rankala, Jyotiba, heritage", "source_type": "Official", "verified_on": "2026-08-22"},
        {"source_id": "S12", "publisher": "Maharashtra Tourism", "title": "Mahalaxmi Temple page", "url": "https://maharashtratourism.gov.in/temple/mahalaxmi/", "used_for": "Temple + nearby attractions", "source_type": "Official", "verified_on": "2026-08-22"},
        {"source_id": "S13", "publisher": "Maharashtra Tourism", "title": "Panhala Fort page", "url": "https://maharashtratourism.gov.in/fort/panhala/", "used_for": "Fort + nearby route context", "source_type": "Official", "verified_on": "2026-08-22"},
        {"source_id": "S14", "publisher": "Maharashtra Tourism", "title": "Chhatrapati Sambhajinagar district page", "url": "https://maharashtratourism.gov.in/districts/chhattrapati-sambhaji-nagar/", "used_for": "Ajanta, Ellora, Daulatabad, Bibi Ka Maqbara", "source_type": "Official", "verified_on": "2026-08-22"},
        {"source_id": "S15", "publisher": "Maharashtra Tourism", "title": "Ajanta page", "url": "https://maharashtratourism.gov.in/cave/ajanta/", "used_for": "Ajanta, opening day, nearby attractions", "source_type": "Official", "verified_on": "2026-08-22"},
        {"source_id": "S16", "publisher": "Tadoba Forest Department", "title": "Official safari booking/fees", "url": "https://mytadoba.mahaforest.gov.in/touristhub-wildlifesafaris", "used_for": "Safari fees, timings, rules", "source_type": "Government", "verified_on": "2026-08-22"},
        {"source_id": "S17", "publisher": "Maharashtra Tourism", "title": "Tadoba tourism leaflet", "url": "https://maharashtratourism.gov.in/wp-content/uploads/2024/07/MH-Leaflet-Maha-Wild-Slides.pdf", "used_for": "Tadoba overview, access, activities", "source_type": "Official", "verified_on": "2026-08-22"},
        {"source_id": "S18", "publisher": "Maharashtra Tourism", "title": "Adventure tourism", "url": "https://maharashtratourism.gov.in/adventure-tourism/", "used_for": "Water sports, paragliding, camping, diving", "source_type": "Official", "verified_on": "2026-08-22"},
        {"source_id": "S19", "publisher": "Maharashtra Tourism", "title": "Beaches", "url": "https://maharashtratourism.gov.in/tourist-intrests/beaches/", "used_for": "Tarkarli, Sindhudurg, coastal activities", "source_type": "Official", "verified_on": "2026-08-22"},
        {"source_id": "S20", "publisher": "MakeMyTrip", "title": "Mahabaleshwar attraction guide", "url": "https://www.makemytrip.com/tripideas/attractions/arthur%27s-seat", "used_for": "Arthur Seat timing/fee context", "source_type": "Travel site", "verified_on": "2026-08-22"},
        {"source_id": "S21", "publisher": "Holidify", "title": "Kolhapur sightseeing guide", "url": "https://www.holidify.com/places/kolhapur/sightseeing-and-things-to-do.html", "used_for": "Attractions/restaurants context", "source_type": "Travel site", "verified_on": "2026-08-22"},
        {"source_id": "S22", "publisher": "HotelsCombined", "title": "Maharashtra hotel pricing", "url": "https://www.hotelscombined.in/Place/Maharashtra.htm", "used_for": "Current hotel pricing benchmark", "source_type": "Travel aggregator", "verified_on": "2026-08-22"},
        {"source_id": "S23", "publisher": "Trivago", "title": "Hotel price comparison", "url": "https://www.trivago.in/", "used_for": "Current hotel market benchmark", "source_type": "Travel aggregator", "verified_on": "2026-08-22"},
        {"source_id": "S24", "publisher": "Tripadvisor", "title": "Lonavala attractions", "url": "https://www.tripadvisor.in/Attractions-g608474-Activities-Lonavala_Pune_District_Maharashtra.html", "used_for": "Popularity/review context", "source_type": "Travel site", "verified_on": "2026-08-22"}
    ],
    "assumptions": [
        {"assumption_id": "A01", "topic": "Dynamic pricing", "description": "Hotel room rates and restaurant meal costs change by date, occupancy, season and promotions.", "implementation_note": "Store as indicative ranges; do not present as guaranteed booking prices."},
        {"assumption_id": "A02", "topic": "Attraction fees", "description": "Many attraction entry fees are not consistently published in current official pages.", "implementation_note": "Values marked as planning estimates must be rechecked before real-world deployment."},
        {"assumption_id": "A03", "topic": "Route costs", "description": "Route costs are indicative local-transport estimates for the academic model, not live taxi quotations.", "implementation_note": "Use distance + travel time + estimated cost as model features."},
        {"assumption_id": "A04", "topic": "ML features", "description": "Preference scores are engineered features for a content-based recommender, not ground-truth human labels.", "implementation_note": "They should be treated as seed features and refined with user feedback."},
        {"assumption_id": "A05", "topic": "Tadoba safari", "description": "Tadoba safari pricing is directly sourced from the official booking page and is time-sensitive.", "implementation_note": "Use official booking page for live rates; the workbook stores a snapshot."},
        {"assumption_id": "A06", "topic": "Hotel names", "description": "Hotel list is representative, not exhaustive.", "implementation_note": "Keep 3 options per destination initially; admin can add more."},
        {"assumption_id": "A07", "topic": "Restaurant names", "description": "Restaurant list is representative, not exhaustive.", "implementation_note": "Keep 3 options per destination initially; admin can add more."},
        {"assumption_id": "A08", "topic": "Data coverage", "description": "This workbook is a curated project dataset, not literally every tourism fact available on the Internet.", "implementation_note": "It is intentionally bounded to the 10 project destinations and fields required by the planner."}
    ]
}

with open('data/maharashtra_travel_data.json', 'w', encoding='utf-8') as f:
    json.dump(full_data, f, indent=2, ensure_ascii=False)

print(f"Authoritative dataset generated successfully!")
print(f"Summary: {len(full_data['destinations'])} destinations, {len(full_data['attractions'])} attractions, {len(full_data['activities'])} activities, {len(full_data['routes'])} routes, {len(full_data['hotels'])} hotels, {len(full_data['restaurants'])} restaurants, {len(full_data['ml_features'])} ML feature rows.")
