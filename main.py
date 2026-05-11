from config import (
    TEMPLATE_PATH,
    DATA_FILE,
    REPORTS_DIR
    )

from document_generator import generate_certificate
from json_manager import load_vehicle_data


def main():

    REPORTS_DIR.mkdir(exist_ok=True)

    # Access the first vehicle record
    vehicle_info = load_vehicle_data(DATA_FILE)

    certificate_path = REPORTS_DIR / (
        "certificate_"
        f"{vehicle_info['CompanyName']}_"
        f"{vehicle_info['Plate']}_"
        f"{vehicle_info['Date']}.docx"
    )

    generate_certificate(
        TEMPLATE_PATH,
        certificate_path,
        vehicle_info
        )

    print(f"Certificate generated successfully: {certificate_path}")

if __name__ == "__main__":
    main()