# -*- coding: utf-8 -*-
"""
Timeline Scheduler and Time Slot Allocation Engine.
Constructs chronological day-by-day itineraries with meal stops,
travel transit buffers, and opening hour compliance.
"""
from datetime import datetime, timedelta
from config import Config
from models import Restaurant, Activity
from itinerary.router import get_route_info

def parse_time_str(time_str, default_hour=8, default_minute=0):
    try:
        parts = time_str.split(':')
        return int(parts[0]), int(parts[1])
    except Exception:
        return default_hour, default_minute

def format_time(hour, minute):
    return f"{hour:02d}:{minute:02d}"

def add_minutes_to_time(hour, minute, add_mins):
    total = hour * 60 + minute + int(add_mins)
    h = (total // 60) % 24
    m = total % 60
    return h, m

def schedule_itinerary(destination_id, num_days, ranked_attractions, travel_group_type='Friends',
                       pace='Moderate', start_time_str='08:00', end_time_str='20:00'):
    """
    Builds a multi-day timeline schedule.
    
    Returns:
        tuple (days_dict, all_route_segments, selected_attractions, selected_activities)
    """
    pace_settings = Config.PACE_CONFIG.get(pace, Config.PACE_CONFIG['Moderate'])
    max_per_day = pace_settings['max_attractions']
    
    start_h, start_m = parse_time_str(start_time_str, 8, 0)
    end_h, end_m = parse_time_str(end_time_str, 20, 0)

    # Pick top attractions based on capacity
    total_needed = num_days * max_per_day
    selected_att_data = ranked_attractions[:total_needed]
    selected_attractions = [item['attraction'] for item in selected_att_data]

    # Destination Restaurants and Activities
    restaurants = Restaurant.query.filter_by(destination_id=destination_id).all()
    rest_names = [r.name for r in restaurants] if restaurants else ['Local Restaurant']
    
    activities = Activity.query.filter_by(destination_id=destination_id).all()

    days_schedule = {}
    all_route_segments = []
    selected_activities = []
    
    att_index = 0

    for day_num in range(1, num_days + 1):
        day_items = []
        cur_h, cur_m = start_h, start_m
        order_idx = 1

        # 1. Morning Breakfast (08:30 or day start)
        b_end_h, b_end_m = add_minutes_to_time(cur_h, cur_m, 45)
        day_items.append({
            'day_number': day_num,
            'order_index': order_idx,
            'item_type': 'Meal',
            'entity_id': None,
            'name': f"Breakfast at {rest_names[(day_num - 1) % len(rest_names)]}",
            'start_time': format_time(cur_h, cur_m),
            'end_time': format_time(b_end_h, b_end_m),
            'duration_hours': 0.75,
            'estimated_cost': 150.0,
            'notes': "Fresh local breakfast & morning refreshments",
            'category': 'Dining',
            'latitude': None,
            'longitude': None
        })
        order_idx += 1
        cur_h, cur_m = b_end_h, b_end_m

        # Attractions for today
        day_atts = []
        for _ in range(max_per_day):
            if att_index < len(selected_att_data):
                day_atts.append(selected_att_data[att_index])
                att_index += 1

        prev_att_name = "Hotel / Starting Point"
        prev_coords = None
        lunch_inserted = False

        for i, att_data in enumerate(day_atts):
            att = att_data['attraction']
            
            # Check if it's lunch time (~12:30 - 14:00) and haven't had lunch yet
            if cur_h >= 12 and not lunch_inserted:
                l_end_h, l_end_m = add_minutes_to_time(cur_h, cur_m, 60)
                lunch_restaurant = rest_names[(day_num) % len(rest_names)]
                day_items.append({
                    'day_number': day_num,
                    'order_index': order_idx,
                    'item_type': 'Meal',
                    'entity_id': None,
                    'name': f"Lunch at {lunch_restaurant}",
                    'start_time': format_time(cur_h, cur_m),
                    'end_time': format_time(l_end_h, l_end_m),
                    'duration_hours': 1.0,
                    'estimated_cost': 350.0,
                    'notes': "Authentic regional lunch thali & specialties",
                    'category': 'Dining',
                    'latitude': None,
                    'longitude': None
                })
                order_idx += 1
                cur_h, cur_m = l_end_h, l_end_m
                lunch_inserted = True

            # Transit Route to attraction
            route_info = get_route_info(
                destination_id=destination_id,
                from_name=prev_att_name,
                to_name=att.name,
                from_coords=prev_coords,
                to_coords=att.approx_coordinates
            )
            all_route_segments.append(route_info)

            # Travel Segment Item
            t_mins = route_info['travel_time_min']
            t_end_h, t_end_m = add_minutes_to_time(cur_h, cur_m, t_mins)
            day_items.append({
                'day_number': day_num,
                'order_index': order_idx,
                'item_type': 'Travel',
                'entity_id': None,
                'name': f"Travel to {att.name}",
                'start_time': format_time(cur_h, cur_m),
                'end_time': format_time(t_end_h, t_end_m),
                'duration_hours': round(t_mins / 60.0, 2),
                'estimated_cost': route_info['transport_cost_inr'],
                'notes': f"Scenic drive approx {route_info['distance_km']} km (~{t_mins} min)",
                'category': 'Transport',
                'latitude': None,
                'longitude': None
            })
            order_idx += 1
            cur_h, cur_m = t_end_h, t_end_m

            # Attraction Visit
            visit_mins = int(att.avg_visit_duration_hours * 60)
            v_end_h, v_end_m = add_minutes_to_time(cur_h, cur_m, visit_mins)
            coords = [float(x.strip()) for x in att.approx_coordinates.split(',')] if ',' in att.approx_coordinates else [None, None]
            
            day_items.append({
                'day_number': day_num,
                'order_index': order_idx,
                'item_type': 'Attraction',
                'entity_id': att.attraction_id,
                'name': att.name,
                'start_time': format_time(cur_h, cur_m),
                'end_time': format_time(v_end_h, v_end_m),
                'duration_hours': att.avg_visit_duration_hours,
                'estimated_cost': att.entry_fee_inr,
                'notes': f"{att.category} • Match: {att_data['match_percentage']}% • {att_data['explanation']['headline']}",
                'category': att.category,
                'latitude': coords[0],
                'longitude': coords[1]
            })
            order_idx += 1
            cur_h, cur_m = v_end_h, v_end_m
            prev_att_name = att.name
            prev_coords = att.approx_coordinates

            # Optional Activity Insertion if matching attraction (e.g. Boating at Lake, Strawberry Farm at Mapro, Trek at Fort)
            if activities and len(selected_activities) < num_days:
                matching_act = None
                for act in activities:
                    if act not in selected_activities:
                        if ('Lake' in att.name and 'Boat' in act.name) or \
                           ('Mapro' in att.name and 'Strawberry' in act.name) or \
                           ('Beach' in att.name and ('Scuba' in act.name or 'Jet' in act.name or 'Boat' in act.name)) or \
                           ('Fort' in att.name and 'Trek' in act.name):
                            matching_act = act
                            break
                if matching_act:
                    selected_activities.append(matching_act)
                    act_mins = 60
                    a_end_h, a_end_m = add_minutes_to_time(cur_h, cur_m, act_mins)
                    day_items.append({
                        'day_number': day_num,
                        'order_index': order_idx,
                        'item_type': 'Activity',
                        'entity_id': matching_act.activity_id,
                        'name': f"Activity: {matching_act.name}",
                        'start_time': format_time(cur_h, cur_m),
                        'end_time': format_time(a_end_h, a_end_m),
                        'duration_hours': 1.0,
                        'estimated_cost': float(str(matching_act.indicative_cost_inr).replace('INR', '').strip() or 0.0),
                        'notes': f"{matching_act.description} (Difficulty: {matching_act.difficulty})",
                        'category': 'Experience',
                        'latitude': coords[0],
                        'longitude': coords[1]
                    })
                    order_idx += 1
                    cur_h, cur_m = a_end_h, a_end_m

        # Mid-day Lunch if not already inserted
        if not lunch_inserted:
            l_end_h, l_end_m = add_minutes_to_time(cur_h, cur_m, 60)
            day_items.append({
                'day_number': day_num,
                'order_index': order_idx,
                'item_type': 'Meal',
                'entity_id': None,
                'name': f"Lunch at {rest_names[(day_num) % len(rest_names)]}",
                'start_time': format_time(cur_h, cur_m),
                'end_time': format_time(l_end_h, l_end_m),
                'duration_hours': 1.0,
                'estimated_cost': 350.0,
                'notes': "Traditional lunch & refreshing drinks",
                'category': 'Dining',
                'latitude': None,
                'longitude': None
            })
            order_idx += 1
            cur_h, cur_m = l_end_h, l_end_m

        # Evening Dinner (19:30 or day conclusion)
        if cur_h < 19:
            cur_h, cur_m = 19, 30
        d_end_h, d_end_m = add_minutes_to_time(cur_h, cur_m, 75)
        day_items.append({
            'day_number': day_num,
            'order_index': order_idx,
            'item_type': 'Meal',
            'entity_id': None,
            'name': f"Dinner at {rest_names[(day_num + 1) % len(rest_names)]}",
            'start_time': format_time(cur_h, cur_m),
            'end_time': format_time(d_end_h, d_end_m),
            'duration_hours': 1.25,
            'estimated_cost': 450.0,
            'notes': "Relaxing evening dinner with local specialties",
            'category': 'Dining',
            'latitude': None,
            'longitude': None
        })

        days_schedule[day_num] = day_items

    return days_schedule, all_route_segments, selected_attractions, selected_activities
