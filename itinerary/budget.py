# -*- coding: utf-8 -*-
"""
Budget Estimation and Optimization Engine.
Calculates costs across 5 distinct categories (Stay, Dining, Entry Fees, Activities, Local Transport)
and automatically suggests budget optimizations when constraints are exceeded.
"""
import math
from models import Hotel, Restaurant

def calculate_budget_breakdown(destination_id, num_days, num_travelers, hotel_pref='Mid-range',
                               selected_attractions=None, selected_activities=None, route_segments=None):
    """
    Computes a comprehensive cost breakdown for a travel plan.
    """
    selected_attractions = selected_attractions or []
    selected_activities = selected_activities or []
    route_segments = route_segments or []
    
    nights = max(num_days - 1, 1) if num_days > 1 else 1
    # 1 room per 2 persons
    rooms_needed = max(math.ceil(num_travelers / 2.0), 1)

    # 1. Hotel Stay Cost
    hotel = Hotel.query.filter_by(destination_id=destination_id, type=hotel_pref).first()
    if not hotel:
        hotel = Hotel.query.filter_by(destination_id=destination_id).first()
    
    nightly_rate = hotel.get_avg_rate() if hotel else 3500.0
    hotel_cost = round(nightly_rate * nights * rooms_needed, 2)

    # 2. Food & Dining Cost
    restaurants = Restaurant.query.filter_by(destination_id=destination_id).all()
    avg_meal = sum(r.get_avg_cost() for r in restaurants) / len(restaurants) if restaurants else 350.0
    
    # 3 meals per day: Breakfast (~0.4x), Lunch (1.0x), Dinner (1.2x) -> 2.6x avg meal
    daily_food_per_person = round(avg_meal * 2.6, 2)
    food_cost = round(daily_food_per_person * num_days * num_travelers, 2)

    # 3. Attraction Entry Fees
    entry_fee_per_person = sum(att.entry_fee_inr for att in selected_attractions)
    entry_fee_cost = round(entry_fee_per_person * num_travelers, 2)

    # 4. Activities Cost
    activity_cost = 0.0
    for act in selected_activities:
        try:
            val = float(str(act.indicative_cost_inr).replace('INR', '').strip())
            activity_cost += val * num_travelers
        except Exception:
            activity_cost += 200.0 * num_travelers
    activity_cost = round(activity_cost, 2)

    # 5. Local Transport Cost
    transport_cost = sum(seg.get('transport_cost_inr', 100.0) for seg in route_segments)
    transport_cost = round(transport_cost, 2)

    total_cost = round(hotel_cost + food_cost + entry_fee_cost + activity_cost + transport_cost, 2)
    per_person_cost = round(total_cost / max(num_travelers, 1), 2)

    cat_pct = {}
    if total_cost > 0:
        cat_pct = {
            'hotel': round((hotel_cost / total_cost) * 100, 1),
            'food': round((food_cost / total_cost) * 100, 1),
            'entry_fees': round((entry_fee_cost / total_cost) * 100, 1),
            'activities': round((activity_cost / total_cost) * 100, 1),
            'transport': round((transport_cost / total_cost) * 100, 1)
        }

    return {
        'hotel_cost': hotel_cost,
        'food_cost': food_cost,
        'entry_fee_cost': entry_fee_cost,
        'activity_cost': activity_cost,
        'transport_cost': transport_cost,
        'total_cost': total_cost,
        'per_person_cost': per_person_cost,
        'selected_hotel': hotel,
        'selected_hotel_id': hotel.hotel_id if hotel else None,
        'selected_hotel_name': hotel.name if hotel else 'Standard Accommodation',
        'category_percentages': cat_pct
    }

def optimize_budget_plan(destination_id, num_days, num_travelers, current_budget_dict, user_max_budget):
    """
    Auto-optimization adjustments if estimated total exceeds target budget.
    """
    total = current_budget_dict['total_cost']
    if total <= user_max_budget:
        return current_budget_dict, "Itinerary is fully within the allotted budget.", "Within Budget"

    notes = []
    opt_dict = dict(current_budget_dict)
    
    # Strategy 1: Hotel Downgrade to Budget
    budget_hotel = Hotel.query.filter(
        Hotel.destination_id == destination_id,
        Hotel.type.in_(['Budget', 'Budget/Mid-range'])
    ).first()
    
    if budget_hotel and opt_dict['selected_hotel_id'] != budget_hotel.hotel_id:
        nights = max(num_days - 1, 1) if num_days > 1 else 1
        rooms = max(math.ceil(num_travelers / 2.0), 1)
        new_hotel_cost = round(budget_hotel.get_avg_rate() * nights * rooms, 2)
        saved = opt_dict['hotel_cost'] - new_hotel_cost
        if saved > 0:
            opt_dict['hotel_cost'] = new_hotel_cost
            opt_dict['selected_hotel'] = budget_hotel
            opt_dict['selected_hotel_id'] = budget_hotel.hotel_id
            opt_dict['selected_hotel_name'] = budget_hotel.name
            notes.append(f"Adjusted accommodation to {budget_hotel.name} (saved INR {int(saved)})")

    # Strategy 2: Optimize Food to standard local dining
    new_total = sum([opt_dict['hotel_cost'], opt_dict['food_cost'], opt_dict['entry_fee_cost'],
                     opt_dict['activity_cost'], opt_dict['transport_cost']])
    
    if new_total > user_max_budget:
        # Scale food cost to budget thalis (Rs 450 per day per person)
        budget_food = round(450.0 * num_days * num_travelers, 2)
        if budget_food < opt_dict['food_cost']:
            food_saved = opt_dict['food_cost'] - budget_food
            opt_dict['food_cost'] = budget_food
            notes.append(f"Recommended authentic budget-friendly local dining/thalis (saved INR {int(food_saved)})")

    # Strategy 3: Optimize optional activities
    new_total = sum([opt_dict['hotel_cost'], opt_dict['food_cost'], opt_dict['entry_fee_cost'],
                     opt_dict['activity_cost'], opt_dict['transport_cost']])
    
    if new_total > user_max_budget and opt_dict['activity_cost'] > 0:
        act_saved = round(opt_dict['activity_cost'] * 0.5, 2)
        opt_dict['activity_cost'] = round(opt_dict['activity_cost'] - act_saved, 2)
        notes.append(f"Selected standard duration activities to optimize costs (saved INR {int(act_saved)})")

    final_total = round(sum([opt_dict['hotel_cost'], opt_dict['food_cost'], opt_dict['entry_fee_cost'],
                             opt_dict['activity_cost'], opt_dict['transport_cost']]), 2)
    opt_dict['total_cost'] = final_total
    opt_dict['per_person_cost'] = round(final_total / max(num_travelers, 1), 2)
    
    status = "Optimized" if final_total <= user_max_budget else "Slightly Over Budget"
    note_text = " • ".join(notes) if notes else "Budget adjustments applied."

    return opt_dict, note_text, status
