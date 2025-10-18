import json
import zipfile
import os

def run_scraper(state, district, court_complex, date):
    # Example scraped data (replace with your real scraper logic)
    results = [
        {"case_no": 1, "title": f"Case in {court_complex}, {district}, {state}"},
        {"case_no": 2, "title": f"Another case on {date}"}
    ]

    # Ensure downloads folder exists
    os.makedirs("downloads", exist_ok=True)

    # Save JSON file
    json_file = f"downloads/results_{date}.json"
    with open(json_file, "w") as f:
        json.dump(results, f, indent=2)

    # Create ZIP containing the JSON
    zip_file = f"downloads/results_{date}.zip"
    with zipfile.ZipFile(zip_file, 'w') as zipf:
        zipf.write(json_file, os.path.basename(json_file))

    # Return metadata and ZIP path
    return results, zip_file
