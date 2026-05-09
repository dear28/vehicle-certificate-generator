from pathlib import Path
import json
from docxtpl import DocxTemplate

# Template path
template_path = Path("templates/template.docx")

# Json file path
data_file = Path("data/example_vehicle.json")

# Reports directory
reports_dir = Path("reports")
reports_dir.mkdir(exist_ok=True)

# Load template
doc = DocxTemplate(template_path)

with open(data_file, "r", encoding="utf-8") as file:
    vehicle_data = json.load(file)

if not vehicle_data:
    raise ValueError("No vehicle data found in JSON file")

# Access the first vehicle record
vehicle_info = vehicle_data[0]

certificate_path = reports_dir / (
    "certificate_"
    f"{vehicle_info['CompanyName']}_"
    f"{vehicle_info['Plate']}_"
    f"{vehicle_info['Date']}.docx"
)

context = {
    'CompanyName': vehicle_info['CompanyName'],
    'Plate': vehicle_info['Plate'],
    'Date': vehicle_info['Date'],    
    'Address': vehicle_info['Address'],
    'City': vehicle_info['City'],
    'State': vehicle_info['State'],
    'CardCode': vehicle_info['CardCode'],
    'MachineType': vehicle_info['MachineType'],
    'VehicleLine': vehicle_info['VehicleLine'],
    'Brand': vehicle_info['Brand'],
    'ChassisSerial': vehicle_info['ChassisSerial'],
    'EngineSerial': vehicle_info['EngineSerial'],
    'ActivationDate': vehicle_info['ActivationDate'],
    'UnitType': vehicle_info['UnitType'],
    'UnitSerial': vehicle_info['UnitSerial'],
    'Imei': vehicle_info['Imei']
}

doc.render(context)
doc.save(certificate_path)

print(f"Certificate generated successfully: {certificate_path}")