import json
import os
import requests
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()

# 1. THE REAL EXTRACT
url = "https://cities-cost-of-living1.p.rapidapi.com/dev/get_cities_details_by_name"

# Target all 46 Indian cities
cities_to_query = [
    {"name": "Gurgaon", "country": "India"},
    {"name": "Chandigarh", "country": "India"},
    {"name": "Mumbai", "country": "India"},
    {"name": "Noida", "country": "India"},
    {"name": "Navi Mumbai", "country": "India"},
    {"name": "Delhi", "country": "India"},
    {"name": "Bangalore", "country": "India"},
    {"name": "Goa", "country": "India"},
    {"name": "Pune", "country": "India"},
    {"name": "Ghaziabad", "country": "India"},
    {"name": "Thane", "country": "India"},
    {"name": "Ranchi", "country": "India"},
    {"name": "Hyderabad", "country": "India"},
    {"name": "Faridabad", "country": "India"},
    {"name": "Chennai", "country": "India"},
    {"name": "Ahmedabad", "country": "India"},
    {"name": "Kolkata", "country": "India"},
    {"name": "Guwahati", "country": "India"},
    {"name": "Lucknow (Lakhnau)", "country": "India"},
    {"name": "Madurai", "country": "India"},
    {"name": "Surat", "country": "India"},
    {"name": "Vadodara", "country": "India"},
    {"name": "Vijayawada", "country": "India"},
    {"name": "Ludhiana", "country": "India"},
    {"name": "Raipur", "country": "India"},
    {"name": "Dehradun", "country": "India"},
    {"name": "Nashik", "country": "India"},
    {"name": "Indore", "country": "India"},
    {"name": "Rajkot", "country": "India"},
    {"name": "Nagpur", "country": "India"},
    {"name": "Ernakulam", "country": "India"},
    {"name": "Visakhapatnam", "country": "India"},
    {"name": "Jaipur", "country": "India"},
    {"name": "Patna", "country": "India"},
    {"name": "Mangalore", "country": "India"},
    {"name": "Coimbatore", "country": "India"},
    {"name": "Bhopal", "country": "India"},
    {"name": "Bhubaneswar", "country": "India"},
    {"name": "Mysore", "country": "India"},
    {"name": "Kochi", "country": "India"},
    {"name": "Agra", "country": "India"},
    {"name": "Jammu", "country": "India"},
    {"name": "Thiruvananthapuram", "country": "India"},
    {"name": "Kozhikode (Calicut)", "country": "India"},
    {"name": "Thrissur", "country": "India"},
    {"name": "Kanpur", "country": "India"}
]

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

    # 2. THE TRANSFORM
    flattened_rows = []

    for city_data in city_list:
        flat_row = {"City": city_data.get("city_name", "Unknown")}

        for item in city_data.get("prices", []):
            name = item.get("item_name", "")
            value = item.get("price", 0)

            if "Milk" in name:
                flat_row["milk_price_inr"] = float(value)
            elif "Apartment" in name:
                flat_row["rent_center_inr"] = float(value)
            elif "Salary" in name:
                flat_row["avg_salary_inr"] = float(value)

        flattened_rows.append(flat_row)

    df = pd.DataFrame(flattened_rows)
    print("\n--- Final Flattened Table ---")
    print(df)

    # 3. THE LOAD (Push to PostgreSQL)
    db_user = "postgres"
    db_password = os.getenv("DB_PASSWORD")
    db_name = "postgres"
    db_port = "5432"

    engine = create_engine(f'postgresql://{db_user}:{db_password}@localhost:{db_port}/{db_name}')

    # Pushing to the new 46-row table name
    df.to_sql('india_cost_of_living', engine, if_exists='replace', index=False)
    print("\n--- Success: Real Data Loaded into PostgreSQL! ---")

else:
    print(f"Request failed with status code {response.status_code}")
    print(response.text)