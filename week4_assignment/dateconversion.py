bs_months = ["Baisakh", "Jestha", "Ashadh", "Shrawan", "Bhadra", "Ashwin",
             "Kartik", "Mangsir", "Poush", "Magh", "Falgun", "Chaitra"]
 
 
def get_ordinal(day):
    if day in (11, 12, 13):
        return f"{day}th"
    last_digit = day % 10
    if last_digit == 1:
        return f"{day}st"
    elif last_digit == 2:
        return f"{day}nd"
    elif last_digit == 3:
        return f"{day}rd"
    else:
        return f"{day}th"
 
 
def convert_date(date_str, from_cal, to_cal):
    parts = date_str.split("-")
    year = int(parts[0])
    month = int(parts[1])
    day = int(parts[2])
 
    if from_cal == to_cal:
        new_year = year
    elif from_cal == "AD" and to_cal == "BS":
        new_year = year + 56
    elif from_cal == "BS" and to_cal == "AD":
        new_year = year - 56
    else:
        new_year = year
 
    # build the result depending on which style is needed
    return new_year, month, day
 
 
def format_date(year, month, day, cal, style):
    if style == "iso":
        month_text = str(month).zfill(2)
        day_text = str(day).zfill(2)
        return f"{year}-{month_text}-{day_text} {cal}"
    else:
        month_name = bs_months[month - 1]
        return f"{get_ordinal(day)} {month_name}, {year} {cal}"
 
 
print()
customers = [
    {"name": "Ramesh Thapa", "date": "1985-06-24", "cal": "AD", "need": "BS", "style": "full"},
    {"name": "Sunita Karki", "date": "2055-09-10", "cal": "BS", "need": "AD", "style": "iso"},
    {"name": "Bikash Rai", "date": "1998-11-30", "cal": "AD", "need": "BS", "style": "nepali"},
    {"name": "Anjali Gurung", "date": "2040-01-05", "cal": "BS", "need": "AD", "style": "full"},
]
 
for customer in customers:
    year, month, day = convert_date(customer["date"], customer["cal"], customer["need"])
    converted_text = format_date(year, month, day, customer["need"], customer["style"])
    print(f"{customer['name']}  | Original: {customer['date']} {customer['cal']} | Converted: {converted_text}")