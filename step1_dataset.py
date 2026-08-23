# Seed Builder Step 1
import json

data = {
  'project': {
    'name': 'Maharashtra Smart Travel Itinerary Planner',
    'snapshot_date': '2026-08-22',
    'scope': 'Curated academic tourism dataset for 10 Maharashtra destinations',
    'authoritative_dataset': True,
    'record_counts': {'destinations': 10, 'attractions': 80, 'activities': 30, 'routes': 33, 'restaurants': 30, 'hotels': 30, 'ml_features': 80}
  },
  'destinations': [],
  'attractions': [],
  'activities': [],
  'routes': [],
  'restaurants': [],
  'hotels': [],
  'ml_features': [],
  'preference_schema': [
    {'field_name': 'nature_preference', 'data_type': 'DECIMAL(2,1)', 'allowed_range': '0.0-1.0', 'meaning': 'Preference for nature'},
    {'field_name': 'adventure_preference', 'data_type': 'DECIMAL(2,1)', 'allowed_range': '0.0-1.0', 'meaning': 'Preference for adventure'},
    {'field_name': 'history_preference', 'data_type': 'DECIMAL(2,1)', 'allowed_range': '0.0-1.0', 'meaning': 'Preference for historical sites'},
    {'field_name': 'religious_preference', 'data_type': 'DECIMAL(2,1)', 'allowed_range': '0.0-1.0', 'meaning': 'Preference for religious sites'},
    {'field_name': 'beach_preference', 'data_type': 'DECIMAL(2,1)', 'allowed_range': '0.0-1.0', 'meaning': 'Preference for beaches'},
    {'field_name': 'wildlife_preference', 'data_type': 'DECIMAL(2,1)', 'allowed_range': '0.0-1.0', 'meaning': 'Preference for wildlife'},
    {'field_name': 'food_preference', 'data_type': 'DECIMAL(2,1)', 'allowed_range': '0.0-1.0', 'meaning': 'Preference for food'},
    {'field_name': 'shopping_preference', 'data_type': 'DECIMAL(2,1)', 'allowed_range': '0.0-1.0', 'meaning': 'Preference for shopping'},
    {'field_name': 'photography_preference', 'data_type': 'DECIMAL(2,1)', 'allowed_range': '0.0-1.0', 'meaning': 'Preference for photography'},
    {'field_name': 'relaxation_preference', 'data_type': 'DECIMAL(2,1)', 'allowed_range': '0.0-1.0', 'meaning': 'Preference for relaxation'},
    {'field_name': 'family_preference', 'data_type': 'DECIMAL(2,1)', 'allowed_range': '0.0-1.0', 'meaning': 'Preference for family-friendly activities'}
  ],
  'sources': [],
  'assumptions': []
}

with open('data/maharashtra_travel_data.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2)

print('Step 1 init complete')
