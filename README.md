# India Cost of Living Data Pipeline & BI Dashboard

End-to-end data pipeline and interactive Metabase dashboard analyzing living costs, rent, groceries, dining, and local purchasing power across 46 Indian cities, benchmarked against New York City (Base-100).

## Tech Stack

- **Extraction & Transformation:** Python, RapidAPI, Pandas
- **Database:** PostgreSQL
- **Orchestration & Containers:** Docker Compose, Apache Airflow
- **Business Intelligence:** Metabase

## Dashboard Preview

![India Cost of Living Dashboard](images/dashboard.png)

## Setup

1. Create a `.env` file in the project root with your `RAPIDAPI_KEY` and `DB_PASSWORD`.
2. Install dependencies: `pip install requests pandas sqlalchemy python-dotenv`.
3. Start the stack with `docker compose up -d`.
