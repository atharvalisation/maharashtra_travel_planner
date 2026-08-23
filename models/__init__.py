# -*- coding: utf-8 -*-
from database.db import db
from models.tourism import Destination, Attraction, Activity, Route, Restaurant, Hotel
from models.ml_features import MLFeature
from models.user import User, UserPreference, Favorite
from models.trip import Trip, Itinerary, ItineraryItem, UserFeedback

__all__ = [
    'db',
    'Destination',
    'Attraction',
    'Activity',
    'Route',
    'Restaurant',
    'Hotel',
    'MLFeature',
    'User',
    'UserPreference',
    'Favorite',
    'Trip',
    'Itinerary',
    'ItineraryItem',
    'UserFeedback'
]
