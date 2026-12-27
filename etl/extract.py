import requests
import json
from pathlib import Path


# API configuration
API_URL = "http://127.0.0.1:8000/incidents"


# Output configuration
OUTPUT_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "raw"
    / "incidents.json"
)


def extract_incidents():

    print("Starting data extraction...")

    try:
        # Send GET request to the API
        response = requests.get(API_URL, timeout=15)

        # Check if the request was successful
        response.raise_for_status()

        # Convert JSON response into Python objects
        incidents = response.json()

        # Check that the response contains a list
        if not isinstance(incidents, list):
            raise ValueError("Unexpected API response format")

        # Create output directory if necessary
        OUTPUT_PATH.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        # Save extracted data
        with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
            json.dump(
                incidents,
                file,
                indent=4,
                ensure_ascii=False
            )

        print(f"Extraction completed: {len(incidents)} incidents")
        print(f"Data saved at: {OUTPUT_PATH}")

        return incidents

    except requests.exceptions.RequestException as error:
        print(f"API connection error: {error}")
        return None

    except (ValueError, json.JSONDecodeError) as error:
        print(f"Data validation error: {error}")
        return None


if __name__ == "__main__":
    extract_incidents()