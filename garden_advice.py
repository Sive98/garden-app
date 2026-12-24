"""
A simple gardening advice application.

The application provides a gardening tip based on the current month.
"""

from datetime import datetime


# TODO 1: Move the advice lookup into a reusable function and document it.
# TODO 2: Replace the hardcoded month-to-season mapping with a more flexible
#         approach that can account for the user's hemisphere.

MONTH_TO_SEASON = {
    1: "Summer",
    2: "Summer",
    3: "Autumn",
    4: "Autumn",
    5: "Autumn",
    6: "Winter",
    7: "Winter",
    8: "Winter",
    9: "Spring",
    10: "Spring",
    11: "Spring",
    12: "Summer",
}

SEASONAL_TIPS = {
    "Spring": "Prepare garden beds, plant new seeds, and watch for new growth.",
    "Summer": "Water plants regularly, mulch the soil, and provide shade where needed.",
    "Autumn": "Collect fallen leaves for compost and prepare plants for cooler weather.",
    "Winter": "Protect sensitive plants from frost and plan your garden for next season.",
}


current_month = datetime.now().month
current_season = MONTH_TO_SEASON[current_month]
gardening_tip = SEASONAL_TIPS[current_season]

print("Welcome to the Garden Advice App!")
print(f"Month: {datetime.now().strftime('%B')}")
print(f"Season: {current_season}")
print(f"Gardening tip: {gardening_tip}")
