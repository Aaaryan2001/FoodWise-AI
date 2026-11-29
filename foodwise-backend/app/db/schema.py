"""
Exact table and view names of the existing "foodwise_db" (taken from Foodwise.sql).

These lists are only used to CHECK the database. The backend never creates,
alters or drops anything.
"""

EXPECTED_TABLES = [
    "organizations",
    "users",
    "food_categories",
    "food_items",
    "ngo_food_preferences",
    "production_records",
    "waste_records",
    "donations",
    "donation_items",
    "donation_requests",
    "delivery_records",
    "food_safety_checks",
    "donation_status_log",
    "production_predictions",
]

EXPECTED_VIEWS = [
    "vw_org_daily_summary",
    "vw_item_waste_ranking",
    "vw_available_donations",
    "vw_ngo_impact_summary",
    "vw_prediction_accuracy",
    "vw_ml_training_data",
]
