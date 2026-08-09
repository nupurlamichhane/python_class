import math

station_name = "Kathmandu Weather Station"

temperatures = [18.4, 22.1, 15.7, 29.3, 11.8, 25.6, 19.2]


def get_average(temps):
    total = 0
    for t in temps:
        total = total + t
    average = total / len(temps)
    return average


def get_deviation(temps):
    mean_value = get_average(temps)   

    squared_diff_sum = 0
    for t in temps:
        squared_diff_sum = squared_diff_sum + (t - mean_value) ** 2

    variance = squared_diff_sum / len(temps)
    deviation = math.sqrt(variance)
    return deviation

# mean_value only exists while get_deviation() is running.
# Once the function finishes, Python removes it from memory.
# So a line like this outside the function would fail:
# print(mean_value)
# NameError: name 'mean_value' is not defined

def get_summary(temps):
    print(f"{station_name} ")
    print(f"Min Temperature: {min(temps)}")
    print(f"Max Temperature: {max(temps)}")
    print(f"Average Temperature: {get_average(temps):.2f}")
    print(f"Standard Deviation: {get_deviation(temps):.2f}")

get_summary(temperatures)