import pandas as pd
from sqlalchemy import create_engine

def load_data():
    # 1. Connect to the PostgreSQL database inside Docker
    # Notice the host is 'postgres', which matches our Docker service name!
    engine = create_engine("postgresql+psycopg2://admin:admin@postgres:5432/data_warehouse")
    
    # 2. Load the dataset
    # We are using a clean, foundational slice of the Indian cost-of-living metrics here.
    # (If you have the full Kaggle CSV downloaded later, you can swap this for pd.read_csv)
    data = {
        "city": ["Mumbai", "Delhi", "Bangalore", "Hyderabad", "Pune"],
        "rent_index": [85.5, 65.2, 70.1, 55.4, 52.8],
        "groceries_index": [75.0, 68.5, 72.3, 65.1, 66.2],
        "restaurant_price_index": [70.2, 60.1, 65.5, 55.2, 57.0],
        "purchasing_power_index": [90.1, 85.0, 105.2, 95.5, 92.3]
    }
    df = pd.DataFrame(data)

    # 3. Push the data into the 'raw_data' loading dock
    print("Loading data into raw_data.cost_of_living...")
    df.to_sql(
        name="cost_of_living",
        con=engine,
        schema="raw_data",
        if_exists="replace",
        index=False
    )
    print("Data loaded successfully!")

if __name__ == "__main__":
    load_data()