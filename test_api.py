import json
import os
import requests
from dotenv import load_dotenv

load_dotenv()

url = "https://cities-cost-of-living1.p.rapidapi.com/dev/get_cities_details_by_name"

# Target specific Indian tech hubs
cities_to_query = [
    {"name": "Mumbai", "country": "India"},
    {"name": "Delhi", "country": "India"},
    {"name": "Bangalore", "country": "India"},
    {"name": "Hyderabad", "country": "India"}
]

# We will only pull INR to keep the table clean
payload = {
    "cities": json.dumps(cities_to_query),
    "currencies": json.dumps(["INR"])
}

headers = {
    "x-rapidapi-key": os.getenv("RAPIDAPI_KEY"),
    "x-rapidapi-host": "cities-cost-of-living1.p.rapidapi.com",
    "Content-Type": "application/x-www-form-urlencoded"
}


print("Fetching data from RapidAPI...")
response = requests.post(url, data=payload, headers=headers)

if response.status_code == 200:
    raw_json = response.json()
    city_list = raw_json.get("data", [])
    
    if city_list:
        # 1. Grab the very first city in the list
        first_city = city_list[0].copy()
        
        # 2. Hide the massive prices list so it doesn't flood the terminal screen
        for key in first_city.keys():
            if isinstance(first_city[key], list):
                first_city[key] = "[MASSIVE LIST HIDDEN]"
                
        # 3. Print the clean dictionary structure!
        print("\n--- Exact City Structure ---")
        print(json.dumps(first_city, indent=2))
    else:
        print("\n--- Error: The 'data' folder is empty. Raw output below: ---")
        print(raw_json)
        
else:
    print(f"Request failed with status code {response.status_code}")
    print(response.text)