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
  },
  destinations: [
    {
      destination_id: 1,
      name: Lonavala,
      district: Pune,
      region: Western Maharashtra,
      destination_type: Hill station / nature / adventure,
      ideal_duration_days: 2,
      best_season: October–May; monsoon for waterfalls,
      approx_coordinates: 18.75,73.41,
      source_url: https://maharashtratourism.gov.in/nature/lonavala/
    },
    {
      destination_id: 2,
      name: Mahabaleshwar,
      district: Satara,
      region: Western Maharashtra,
      destination_type: Hill station / nature / heritage,
      ideal_duration_days: 2-3,
      best_season: October–June; monsoon for greenery,
      approx_coordinates: 17.93,73.65,
      source_url: https://maharashtratourism.gov.in/nature/mahabaleshwar/
    },
    {
      destination_id: 3,
      name: Matheran,
      district: Raigad,
      region: Konkan / Western Ghats,
      destination_type: Hill station / viewpoints / trekking,
      ideal_duration_days: 2,
      best_season: October–May; monsoon for greenery,
      approx_coordinates: 18.99,73.27,
      source_url: https://maharashtratourism.gov.in/nature/matheran/
    },
    {
      destination_id: 4,
      name: Alibaug,
      district: Raigad,
      region: Konkan,
      destination_type: Beach / forts / leisure,
      ideal_duration_days: 2,
      best_season: October–March,
      approx_coordinates: 18.64,72.87,
      source_url: https://maharashtratourism.gov.in/districts/raigad/
    },
    {
      destination_id: 5,
      name: Tarkarli,
      district: Sindhudurg,
      region: Konkan,
      destination_type: Beach / water sports / heritage,
      ideal_duration_days: 2-3,
      best_season: October–May for water sports; October–March generally best,
      approx_coordinates: 16.06,73.47,
      source_url: https://maharashtratourism.gov.in/beach/tarkarli/
    },
    {
      destination_id: 6,
      name: Ratnagiri–Ganpatipule,
      district: Ratnagiri,
      region: Konkan,
      destination_type: Beach / pilgrimage / coastal heritage,
      ideal_duration_days: 2,
      best_season: October–March,
      approx_coordinates: 17.14,73.27,
      source_url: https://maharashtratourism.gov.in/beach/ganpatipule/
    },
    {
      destination_id: 7,
      name: Nashik,
      district: Nashik,
      region: North Maharashtra,
      destination_type: Pilgrimage / heritage / vineyards / nature,
      ideal_duration_days: 2-3,
      best_season: October–March,
      approx_coordinates: 20.01,73.79,
      source_url: https://maharashtratourism.gov.in/districts/nashik/
    },
    {
      destination_id: 8,
      name: Kolhapur,
      district: Kolhapur,
      region: Southern Maharashtra,
      destination_type: Pilgrimage / heritage / food / nature,
      ideal_duration_days: 2-3,
      best_season: October–March,
      approx_coordinates: 16.70,74.24,
      source_url: https://maharashtratourism.gov.in/districts/kolhapur/
    },
    {
      destination_id: 9,
      name: Chhatrapati Sambhajinagar,
      district: Chhatrapati Sambhajinagar,
      region: Marathwada,
      destination_type: Heritage / caves / pilgrimage,
      ideal_duration_days: 2-3,
      best_season: October–March,
      approx_coordinates: 19.88,75.34,
      source_url: https://maharashtratourism.gov.in/districts/chhattrapati-sambhaji-nagar/
    },
    {
      destination_id: 10,
      name: Tadoba–Andhari Tiger Reserve,
      district: Chandrapur,
      region: Vidarbha,
      destination_type: Wildlife / safari / nature,
      ideal_duration_days: 2-3,
      best_season: March–May for wildlife; Oct–Feb pleasant,
      approx_coordinates: 20.25,79.30,
      source_url: https://mytadoba.mahaforest.gov.in/touristhub-wildlifesafaris
    }
  ]
}

print('Destinations count:', len(data['destinations']))
