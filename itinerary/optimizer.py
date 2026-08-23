# -*- coding: utf-8 -*-
"""
Master Itinerary Optimizer.
Orchestrates AIML Recommendations, Chronological Timeline Scheduling,
Routing Analysis, and Category Budget Optimization.
"""
from database.db import db
from models import Trip, Itinerary, ItineraryItem, Destination, Hotel, Restaurant
from ml.recommender import recommender
from itinerary.scheduler import schedule_itinerary
from itinerary.budget import calculate_budget_breakdown, optimize_budget_plan

class ItineraryOptimizer:
    def create_itinerary(self, destination_id, num_days=3, budget=12000.0,
                         travel_group_type='Friends', num_travelers=4, pace='Moderate',
                         daily_start_time='08:00', daily_end_time='20:00',
                         hotel_pref='Mid-range', selected_interests=None,
                         user_preference_obj=None, trip_id=None, persist=False):
        """
        Generates an optimized multi-day itinerary.
        
        Returns:
            dict: Complete itinerary package with day schedules, budget summary,
                  map markers, XAI insights, and persistent DB model if requested.
        """
        dest = Destination.query.get(destination_id)
        if not dest:
            raise ValueError(f"Destination with id {destination_id} not found.")

        # 1. AIML Recommendation Ranking
        ranked_attractions = recommender.rank_attractions(
            destination_id=destination_id,
            selected_interests=selected_interests,
            travel_type=travel_group_type,
            budget=budget,
            num_days=num_days,
            num_travelers=num_travelers,
            pace=pace,
            user_preference_obj=user_preference_obj,
            top_n=20
        )

        # 2. Timeline Scheduling & Routing
        days_schedule, route_segments, selected_attractions, selected_activities = schedule_itinerary(
            destination_id=destination_id,
            num_days=num_days,
            ranked_attractions=ranked_attractions,
            travel_group_type=travel_group_type,
            pace=pace,
            start_time_str=daily_start_time,
            end_time_str=daily_end_time
        )

        # 3. Budget Aggregation
        initial_budget = calculate_budget_breakdown(
            destination_id=destination_id,
            num_days=num_days,
            num_travelers=num_travelers,
            hotel_pref=hotel_pref,
            selected_attractions=selected_attractions,
            selected_activities=selected_activities,
            route_segments=route_segments
        )

        # 4. Budget Optimization Constraint Solving
        final_budget, opt_notes, budget_status = optimize_budget_plan(
            destination_id=destination_id,
            num_days=num_days,
            num_travelers=num_travelers,
            current_budget_dict=initial_budget,
            user_max_budget=budget
        )

        # Flat list of items
        flat_items = []
        for day_num, items in days_schedule.items():
            flat_items.extend(items)

        # Map markers (attractions with coordinates)
        map_markers = []
        for att in selected_attractions:
            try:
                lat, lng = [float(x.strip()) for x in att.approx_coordinates.split(',')]
                map_markers.append({
                    'name': att.name,
                    'category': att.category,
                    'lat': lat,
                    'lng': lng,
                    'rating': att.rating,
                    'entry_fee': att.entry_fee_inr,
                    'image_url': att.image_url
                })
            except Exception:
                pass

        # Destination center coords
        try:
            c_lat, c_lng = [float(x.strip()) for x in dest.approx_coordinates.split(',')]
        except Exception:
            c_lat, c_lng = 18.0, 74.0

        # Recommended Hotels & Restaurants for display
        destination_hotels = [h.to_dict() for h in Hotel.query.filter_by(destination_id=destination_id).all()]
        destination_restaurants = [r.to_dict() for r in Restaurant.query.filter_by(destination_id=destination_id).all()]

        result_dict = {
            'destination': dest.to_dict(),
            'num_days': num_days,
            'budget': budget,
            'travel_group_type': travel_group_type,
            'num_travelers': num_travelers,
            'pace': pace,
            'daily_start_time': daily_start_time,
            'daily_end_time': daily_end_time,
            'hotel_preference': hotel_pref,
            'selected_interests': selected_interests or [],
            'days_schedule': days_schedule,
            'flat_items': flat_items,
            'budget_summary': final_budget,
            'budget_notes': opt_notes,
            'budget_status': budget_status,
            'selected_hotel': final_budget.get('selected_hotel'),
            'map_center': {'lat': c_lat, 'lng': c_lng},
            'map_markers': map_markers,
            'destination_hotels': destination_hotels,
            'destination_restaurants': destination_restaurants,
            'ranked_recommendations': ranked_attractions
        }

        # 5. Persistent DB saving if requested
        if persist and trip_id:
            # Delete old itinerary if exists
            old_itin = Itinerary.query.filter_by(trip_id=trip_id).first()
            if old_itin:
                db.session.delete(old_itin)
                db.session.commit()

            itinerary_record = Itinerary(
                trip_id=trip_id,
                total_estimated_cost=final_budget['total_cost'],
                hotel_cost=final_budget['hotel_cost'],
                food_cost=final_budget['food_cost'],
                entry_fee_cost=final_budget['entry_fee_cost'],
                activity_cost=final_budget['activity_cost'],
                transport_cost=final_budget['transport_cost'],
                budget_status=budget_status,
                selected_hotel_id=final_budget.get('selected_hotel_id'),
                notes=opt_notes
            )
            db.session.add(itinerary_record)
            db.session.flush()

            for item in flat_items:
                item_rec = ItineraryItem(
                    itinerary_id=itinerary_record.itinerary_id,
                    day_number=item['day_number'],
                    order_index=item['order_index'],
                    item_type=item['item_type'],
                    entity_id=item['entity_id'],
                    name=item['name'],
                    start_time=item['start_time'],
                    end_time=item['end_time'],
                    duration_hours=item['duration_hours'],
                    estimated_cost=item['estimated_cost'],
                    notes=item['notes'],
                    category=item.get('category'),
                    latitude=item.get('latitude'),
                    longitude=item.get('longitude')
                )
                db.session.add(item_rec)
            
            db.session.commit()
            result_dict['itinerary_id'] = itinerary_record.itinerary_id

        return result_dict

optimizer = ItineraryOptimizer()
