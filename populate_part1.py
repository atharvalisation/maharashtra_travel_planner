import json

data = json.load(open('data/maharashtra_travel_data.json', 'r', encoding='utf-8'))

data['activities'] = [
  {"activity_id": 1, "destination_id": 1, "name": "Trekking", "description": "Rajmachi / Lohagad / Duke's Nose routes", "indicative_cost_inr": "200", "duration": "2-6h", "difficulty": "Moderate", "weather_dependency": "Medium"},
  {"activity_id": 2, "destination_id": 1, "name": "Camping", "description": "Pawna Lake camping", "indicative_cost_inr": "1500", "duration": "Overnight", "difficulty": "Easy", "weather_dependency": "Medium"},
  {"activity_id": 3, "destination_id": 1, "name": "Paragliding", "description": "Kamshet tandem flight near Lonavala", "indicative_cost_inrn": "2500", "duration": "1-2h", "difficulty": "Moderate", "weather_dependency": "High"},
  {"activity_id": 4, "destination_id": 2, "name": "Boating", "description": "Venna Lake boat ride", "indicative_cost_inr": "500", "duration": "0.5h", "difficulty": "Easy", "weather_dependency": "Medium"},
  {"activity_id": 5, "destination_id": 2, "name": "Horse Riding", "description": "Venna Lake / sightseeing horse ride", "indicative_cost_inr": "500", "duration": "1h", "difficulty": "Easy", "weather_dependency": "Medium"},
  {"activity_id": 6, "destination_id": 2, "name": "Strawberry Experience", "description": "Farm / fruit products", "indicative_cost_inr": "300", "duration": "1-2h", "difficulty": "Easy", "weather_dependency": "Low"},
  {"activity_id": 7, "destination_id": 3, "name": "Horse Riding", "description": "Matheran local sightseeing", "indicative_cost_inr": "500", "duration": "1-2h", "difficulty": "Easy", "weather_dependency": "Medium"},
  {"activity_id": 8, "destination_id": 3, "name": "Toy Train", "description": "Neral-Matheran heritage railway", "indicative_cost_inrn": "100", "duration": "2-2.5h", "difficulty": "Easy", "weather_dependency": "Medium"},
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
  {"activity_id": 26, "destination_id": 9, "name": "Cave Exploration", "description": "Ajanta/Ellora guided interpretation", "indicative_cost_inrn": "500", "duration": "2-4h", "difficulty": "Easy", "weather_dependency": "Low"},
  {"activity_id": 27, "destination_id": 9, "name": "Photography", "description": "Ajanta/Ellora heritage photography", "indicative_cost_inrn": "0", "duration": "2-4h", "difficulty": "Easy", "weather_dependency": "Low"},
  {"activity_id": 28, "destination_id": 10, "name": "Core Jeep Safari", "description": "Tadoba core", "indicative_cost_inr": "5800", "duration": "4h", "difficulty": "Moderate", "weather_dependency": "High"},
  {"activity_id": 29, "destination_id": 10, "name": "Buffer Jeep Safari", "description": "Tadoba buffer", "indicative_cost_inr": "6000", "duration": "4h", "difficulty": "Moderate", "weather_dependency": "High"},
  {"activity_id": 30, "destination_id": 10, "name": "Full-day Photography Safari", "description": "Tadoba photography safari", "indicative_cost_inrn": "50000", "duration": "Full day", "difficulty": "Hard", "weather_dependency": "High"}
]

data["routes"] = [
  {"route_id": 1, "destination_id": 1, "destination": "Lonavala", "from_attraction": "Lonavala", "to_attraction": "Bhushi Dam", "distance_km": 8, "travel_time_min": 25, "indicative_transport_cost_inr": 150},
  {"route_id": 2, "destination_id": 1, "destination": "Lonavala", "from_attraction": "Bhushi Dam", "to_attraction": "Lohagad Fort", "distance_km": 18, "travel_time_min": 45, "indicative_transport_cost_inr": 300},
  {"route_id": 3, "destination_id": 1, "destination": "Lonavala", "from_attraction": "Lohagad Fort", "to_attraction": "Karla Caves", "distance_km": 22, "travel_time_min": 45, "indicative_transport_cost_inr": 350},
  {"route_id": 4, "destination_id": 1, "destination": "Lonavala", "from_attraction": "Karla Caves", "to_attraction": "Pawna Lake", "distance_km": 30, "travel_time_min": 60, "indicative_transport_cost_inr": 500},
  {"route_id": 5, "destination_id": 2, "destination": "Mahabaleshwar", "from_attraction": "Venna Lake", "to_attraction": "Mapro Garden", "distance_km": 7, "travel_time_min": 20, "indicative_transport_cost_inr": 150},
  {"route_id": 6, "destination_id": 2, "destination": "Mahabaleshwar", "from_attraction": "Mapro Garden", "to_attraction": "Arthur's Seat", "distance_km": 16, "travel_time_min": 40, "indicative_transport_cost_inr": 300},
  {"route_id": 7, "destination_id": 2, "destination": "Mahabaleshwar", "from_attraction": "Arthur's Seat", "to_attraction": "Pratapgad Fort", "distance_km": 30, "travel_time_min": 60, "indicative_transport_cost_inr": 600},
  {"route_id": 8, "destination_id": 2, "destination": "Mahabaleshwar", "from_attraction": "Venna Lake", "to_attraction": "Elephant's Head Point", "distance_km": 7, "travel_time_min": 20, "indicative_transport_cost_inrn": 150},
  {"route_id": 9, "destination_id": 3, "destination": "Matheran", "from_attraction": "Charlotte Lake", "to_attraction": "Louisa Point", "distance_km": 2, "travel_time_min": 30, "indicative_transport_cost_inr": 200},
  {"route_id": 10, "destination_id": 3, "destination": "Matheran", "from_attraction": "Louisa Point", "to_attraction": "Panorama Point", "distance_km": 2, "travel_time_min": 30, "indicative_transport_cost_inr": 200},
  {"route_id": 11, "destination_id": 3, "destination": "Matheran", "from_attraction": "Panorama Point", "to_attraction": "Echo Point", "distance_km": 2, "travel_time_min": 30, "indicative_transport_cost_inr": 200},
  {"route_id": 12, "destination_id": 4, "destination": "Alibaug", "from_attraction": "Alibaug Beach", "to_attraction": "Kolaba Fort", "distance_km": 2, "travel_time_min": 20, "indicative_transport_cost_inr": 100},
  {"route_id": 13, "destination_id": 4, "destination": "Alibaug", "from_attraction": "Alibaug Beach", "to_attraction": "Nagaon Beach", "distance_km": 8, "travel_time_min": 25, "indicative_transport_cost_inr": 250},
  {"route_id": 14, "destination_id": 4, "destination": "Alibaug", "from_attraction": "Nagaon Beach", "to_attraction": "Kashid Beach", "distance_km": 32, "travel_time_min": 60, "indicative_transport_cost_inrn": 600},
  {"route_id": 15, "destination_id": 4, "destination": "Alibaug", "from_attraction": "Kashid Beach", "to_attraction": "Murud-Janjira Fort", "distance_km": 22, "travel_time_min": 45, "indicative_transport_cost_inrn": 450},
  {"route_id": 16, "destination_id": 5, "destination": "Tarkarli", "from_attraction": "Tarkarli Beach", "to_attraction": "Sindhudurg Fort", "distance_km": 7, "travel_time_min": 25, "indicative_transport_cost_inr": 150},
  {"route_id": 17, "destination_id": 5, "destination": "Tarkarli", "from_attraction": "Sindhudurg Fort", "to_attraction": "Rock Garden Malvan", "distance_km": 7, "travel_time_min": 20, "indicative_transport_cost_inr": 150},
  {"route_id": 18, "destination_id": 5, "destination": "Tarkarli", "from_attraction": "Tarkarli Beach", "to_attraction": "Devbag Sangam", "distance_km": 8, "travel_time_min": 25, "indicative_transport_cost_inrn": 200},
  {"route_id": 19, "destination_id": 6, "destination": "Ratnagiri-ÑGanpatipule", "from_attraction": "Ganpatipule Beach", "to_attraction": "Shri Ganpati Temple", "distance_km": 1, "travel_time_min": 10, "indicative_transport_cost_inrn": 50},
  {"route_id": 20, "destination_id": 6, "destination": "Ratnagiri-ÕGanpatipule", "from_attraction": "Ganpatipule Beach", "to_attraction": "Jaigad Fort", "distance_km": 20, "travel_time_min": 45, "indicative_transport_cost_inr": 400},
  {"route_id": 21, "destination_id": 6, "destination": "Ratnagiri-ÑGanpatipule", "from_attraction": "Jaigad Fort", "to_attraction": "Jaigad Lighthouse", "distance_km": 2, "travel_time_min": 10, "indicative_transport_cost_inr": 50},
  {"route_id": 22, "destination_id": 7, "destination": "Nashik", "from_attraction": "Panchavati", "to_attraction": "Ramkund", "distance_km": 1, "travel_time_min": 10, "indicative_transport_cost_inr": 50},
  {"route_id": 23, "destination_id": 7, "destination": "Nashik", "from_attraction": "Pandavleni Caves", "to_attraction": "Sula Vineyards", "distance_km": 15, "travel_time_min": 35, "indicative_transport_cost_inr": 300},
  {"route_id": 24, "destination_id": 7, "destination": "Nashik", "from_attraction": "Panchavati", "to_attraction": "Trimbakeshwar Temple", "distance_km": 30, "travel_time_min": 60, "indicative_transport_cost_inrn": 500},
  {"route_id": 25, "destination_id": 8, "destination": "Kolhapur", "from_attraction": "Mahalaxmi Temple", "to_attraction": "Rankala Lake", "distance_km": 3, "travel_time_min": 15, "indicative_transport_cost_inr": 100},
  {"route_id": 26, "destination_id": 8, "destination": "Kolhapur", "from_attraction": "Mahalaxmi Temple", "to_attraction": "New Palace Museum", "distance_km": 3, "travel_time_min": 15, "indicative_transport_cost_inrn": 100},
  {"route_id": 27, "destination_id": 8, "destination": "Kolhapur", "from_attraction": "Panhala Fort", "to_attraction": "Jyotiba Temple", "distance_km": 16, "travel_time_min": 35, "indicative_transport_cost_inrn": 300},
  {"route_id": 28, "destination_id": 9, "destination": "Chhatrapati Sambhajinagar", "from_attraction": "Bibi Ka Maqbara", "to_attraction": "Daulatabad Fort", "distance_km": 15, "travel_time_min": 35, "indicative_transport_cost_inrn": 300},
  {"route_id": 29, "destination_id": 9, "destination": "Chhatrapati Sambhajinagar", "from_attraction": "Daulatabad Fort", "to_attraction": "Ellora Caves", "distance_km": 3, "travel_time_min": 10, "indicative_transport_cost_inr": 80},
  {"route_id": 30, "destination_id": 9, "destination": "Chhatrapati Sambhajinagar", "from_attraction": "Ellora Caves", "to_attraction": "Grishneshwar Temple", "distance_km": 1, "travel_time_min": 5, "indicative_transport_cost_inr": 50},
  {"route_id": 31, "destination_id": 9, "destination": "Chhatrapati Sambhajinagar", "from_attraction": "Bibi Ka Maqbara", "to_attraction": "Soneri Mahal", "distance_km": 4, "travel_time_min": 15, "indicative_transport_cost_inr": 100},
  {"route_id": 32, "destination_id": 10, "destination": "Tadoba", "from_attraction": "Moharli Gate", "to_attraction": "Tadoba Lake", "distance_km": 5, "travel_time_min": 15, "indicative_transport_cost_inr": 100},
  {"route_id": 33, "destination_id": 10, "destination": "Tadoba", "from_attraction": "Moharli Gate", "to_attraction": "Kolara Gate", "distance_km": 50, "travel_time_min": 90, "indicative_transport_cost_inrn": 1200}
]

with open('data/maharashtra_travel_data.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2)
print(f'Added {len(activities)} activities and {len(routes)} routes!')
