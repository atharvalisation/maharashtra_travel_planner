import json

data = {
   project: {
    name: Maharashtra Smart Travel Itinerary Planner,
    snapshot_date: 2026-08-22,
    scope: Curated academic tourism dataset for 10 Maharashtra destinations,
    authoritative_dataset: True,
    record_counts: {
      destinations: 10,
      attractions: 80,
      activities: 30,
      routes: 33,
      restaurants: 30,
      hotels: 30,
      ml_features: 80
    }
  }
}

with open('data/maharashtra_travel_data.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2)

print('Initialized successfully!')
