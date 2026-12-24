"""Provide gardening advice based on the current month and season."""

from datetime import datetime


# Southern Hemisphere seasonal mapping (existing application behaviour).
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
    "Spring": (
        "Prepare garden beds, plant new seeds, and watch for new growth."
    ),
    "Summer": (
        "Water plants regularly, mulch the soil, and provide shade where needed."
    ),
    "Autumn": (
        "Collect fallen leaves for compost and prepare plants for cooler weather."
    ),
    "Winter": (
        "Protect sensitive plants from frost and plan your garden for next season."
    ),
}


def get_current_month():
    """Return the current month number and its full name."""
    current_date = datetime.now()
    return current_date.month, current_date.strftime("%B")


def get_season(month):
    """Return the season associated with a month."""
    if not isinstance(month, int) or not 1 <= month <= 12:
        raise ValueError("Month must be an integer from 1 to 12.")

    return MONTH_TO_SEASON[month]


def get_gardening_tip(season):
    """Return the gardening tip associated with a season."""
    if season not in SEASONAL_TIPS:
        raise ValueError(f"Unknown season: {season}")

    return SEASONAL_TIPS[season]


def display_gardening_advice():
    """Display gardening advice for the current month."""
    month_number, month_name = get_current_month()
    season = get_season(month_number)
    tip = get_gardening_tip(season)

    print("Welcome to the Garden Advice App!")
    print(f"Month: {month_name}")
    print(f"Season: {season}")
    print(f"Gardening tip: {tip}")


if __name__ == "__main__":
    display_gardening_advice()
