"""Provide gardening advice based on the month and hemisphere."""

from datetime import datetime


NORTHERN_MONTH_TO_SEASON = {
    1: "Winter",
    2: "Winter",
    3: "Spring",
    4: "Spring",
    5: "Spring",
    6: "Summer",
    7: "Summer",
    8: "Summer",
    9: "Autumn",
    10: "Autumn",
    11: "Autumn",
    12: "Winter",
}

SOUTHERN_MONTH_TO_SEASON = {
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


def get_season(month, hemisphere="Southern"):
    """Return the season for a month in the selected hemisphere."""
    if not isinstance(month, int) or not 1 <= month <= 12:
        raise ValueError("Month must be an integer from 1 to 12.")

    hemisphere = hemisphere.strip().lower()

    if hemisphere == "northern":
        month_to_season = NORTHERN_MONTH_TO_SEASON
    elif hemisphere == "southern":
        month_to_season = SOUTHERN_MONTH_TO_SEASON
    else:
        raise ValueError(
            "Hemisphere must be Northern or Southern."
        )

    return month_to_season[month]


def get_gardening_tip(season):
    """Return the gardening tip associated with a season."""
    if season not in SEASONAL_TIPS:
        raise ValueError(f"Unknown season: {season}")

    return SEASONAL_TIPS[season]


def display_gardening_advice(hemisphere="Southern"):
    """Display gardening advice for the selected hemisphere."""
    month_number, month_name = get_current_month()
    season = get_season(month_number, hemisphere)
    tip = get_gardening_tip(season)

    print("Welcome to the Garden Advice App!")
    print(f"Month: {month_name}")
    print(f"Hemisphere: {hemisphere.title()}")
    print(f"Season: {season}")
    print(f"Gardening tip: {tip}")


def main():
    """Ask the user to select a hemisphere and display advice."""
    print("Select your hemisphere:")
    print("1. Northern")
    print("2. Southern")

    choice = input("Enter 1 or 2 (default is 2): ").strip()

    if choice == "":
        hemisphere = "Southern"
    elif choice == "1":
        hemisphere = "Northern"
    elif choice == "2":
        hemisphere = "Southern"
    else:
        print("Invalid selection. Please enter 1 or 2.")
        return

    display_gardening_advice(hemisphere)


if __name__ == "__main__":
    main()
