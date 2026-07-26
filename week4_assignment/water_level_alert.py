def check_water_level(location, level_metres):
    if level_metres < 3:
        result = "Safe"
    elif level_metres <= 5:
        result = "Warning — Alert nearby villages"
    else:
        result = "DANGER — Evacuate immediately!"
 
    print(f"{location} ({level_metres} m): {result}")
    return result
 
 
print()
sensors = [
    ("Chatara", 2.8),
    ("Tribeni Ghat", 5.4),
    ("Koshi Barrage", 4.1),
    ("Sunsari Bridge", 1.9),
    ("Saptakoshi Camp", 6.0),
]
 
for location, level in sensors:
    check_water_level(location, level)