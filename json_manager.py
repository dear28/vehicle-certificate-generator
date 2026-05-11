import json


def load_vehicle_data(data_file):

    with open(data_file, "r", encoding="utf-8") as file:
        vehicle_data = json.load(file)

    if not vehicle_data:
        raise ValueError("No vehicle data found in JSON file")
    
    return vehicle_data[0]