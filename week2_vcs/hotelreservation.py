def run_hotel_booking():
    total_capacity = 20
    free_rooms = 20
    reservations = []

    print("Welcome to the Hotel Booking Desk")
    print(f"Rooms currently available: {free_rooms}\n")

    while free_rooms > 0:
        guest = input("Enter guest name (or 'stop' to finish): ").strip()
        if guest.lower() == 'stop':
            break

        try:
            rooms_needed = int(input(f"How many rooms does {guest} need? "))
        except ValueError:
            print("That's not a valid number.\n")
            continue

        if rooms_needed <= 0:
            print("Room count must be at least 1.\n")
            continue

        if rooms_needed <= free_rooms:
            free_rooms -= rooms_needed
            reservations.append((guest, rooms_needed))
            print(f"Reserved {rooms_needed} room(s) for {guest}!")
            print(f"Rooms left: {free_rooms}\n")
        else:
            print(f"Sorry {guest}, only {free_rooms} room(s) remain.\n")

        if free_rooms == 0:
            print("Fully booked — reservations closed.\n")
            break

    booked_total = total_capacity - free_rooms
    print("\n=== Booking Summary ===")
    for guest, rooms in reservations:
        print(f"{guest}: {rooms} room(s)")
    print(f"\nTotal rooms reserved: {booked_total}")
    print(f"Rooms still free: {free_rooms}")

if __name__ == "__main__":
    run_hotel_booking()