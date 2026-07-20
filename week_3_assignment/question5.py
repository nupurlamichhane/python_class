trips = [
    {"distance": 1.5, "hour": 14},
    {"distance": 5.0, "hour": 22},
    {"distance": 12.0, "hour": 3},
    {"distance": 8.5, "hour": 10},
    {"distance": 2.0, "hour": 23},
]

BASE_FARE = 150
MID_RATE = 35
FAR_RATE = 28
SURCHARGE_PERCENT = 10

trip_number = 1

for trip in trips:
    km = trip["distance"]
    hour = trip["hour"]

    if km <= 2:
        total_fare = BASE_FARE
    elif km <= 10:
        extra_km = km - 2
        total_fare = BASE_FARE + (extra_km * MID_RATE)
    else:
        mid_distance_charge = 8 * MID_RATE
        remaining_km = km - 10
        total_fare = BASE_FARE + mid_distance_charge + (remaining_km * FAR_RATE)

    night_trip = hour >= 22 or hour < 5
    if night_trip:
        surcharge = total_fare * (SURCHARGE_PERCENT / 100)
        total_fare = total_fare + surcharge

    print(f"Trip {trip_number}: {km} km at {hour}:00")
    if night_trip:
        print("  Night surcharge: Yes (10% added)")
    else:
        print("  Night surcharge: No")
    print(f"  Fare: NPR {total_fare:.2f}\n")

    trip_number += 1
    