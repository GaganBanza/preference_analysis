#!/usr/bin/env python3
"""
Load Users Table with Synthetic Demographics

Reads distinct user_ids from preference_documents and populates
the users table with synthetic demographic data.
"""

import random
import sys
from pathlib import Path
from datetime import datetime

from google.cloud import bigquery
from google.oauth2 import service_account

sys.path.append(str(Path(__file__).parent.parent))
import config


# ============================================================================
# Synthetic Data Configuration
# ============================================================================

AGE_RANGE = (18, 65)

COUNTRY_CITY_MAP = {
    "US": ["New York", "San Francisco", "Los Angeles", "Chicago", "Seattle"],
    "IN": ["Mumbai", "Bengaluru", "Delhi", "Hyderabad", "Chennai"],
    "GB": ["London", "Manchester", "Birmingham", "Edinburgh"],
    "DE": ["Berlin", "Munich", "Hamburg", "Frankfurt"],
    "BR": ["São Paulo", "Rio de Janeiro", "Brasília"],
}

GENDERS = ["male", "female", "other", "prefer_not_to_say"]
INCOME_BUCKETS = ["low", "lower_middle", "upper_middle", "high"]


# ============================================================================
# Main Functions
# ============================================================================

def get_distinct_user_ids(client: bigquery.Client) -> list[str]:
    """Fetch distinct user_ids from preference_documents."""
    query = f"""
    SELECT DISTINCT user_id
    FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.preference_documents`
    ORDER BY user_id
    """
    results = client.query(query).result()
    return [row.user_id for row in results]


def generate_user_row(user_id: str) -> dict:
    """Generate synthetic demographic data for one user."""
    country = random.choice(list(COUNTRY_CITY_MAP.keys()))
    city = random.choice(COUNTRY_CITY_MAP[country])
    age = random.randint(*AGE_RANGE)
    gender = random.choice(GENDERS)
    income_bucket = random.choice(INCOME_BUCKETS)
    
    now_iso = datetime.utcnow().isoformat() + "Z"
    
    return {
        "user_id": user_id,
        "age": age,
        "city": city,
        "country": country,
        "gender": gender,
        "income_bucket": income_bucket,
        "created_at": now_iso,
        "updated_at": now_iso,
    }


def load_users(client: bigquery.Client) -> None:
    """Load user demographic data from preference_documents."""
    print("Fetching distinct user IDs from preference_documents...")
    user_ids = get_distinct_user_ids(client)
    
    if not user_ids:
        print("⚠ No users found in preference_documents. Nothing to load.")
        return
    
    print(f"Found {len(user_ids)} distinct users")
    print("Generating synthetic demographic data...")
    
    rows_to_insert = [generate_user_row(uid) for uid in user_ids]
    
    table_id = f"{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.users"
    table = client.get_table(table_id)
    
    errors = client.insert_rows_json(table, rows_to_insert)
    if errors:
        print(f"⚠ Errors inserting rows (first 3): {errors[:3]}")
    else:
        print(f"✓ Successfully loaded {len(rows_to_insert)} users")


def main() -> int:
    print("=" * 60)
    print("Load Users Table")
    print("=" * 60)
    print(f"Project: {config.GCP_PROJECT_ID}")
    print(f"Dataset: {config.GCP_DATASET_ID}\n")
    
    try:
        credentials = service_account.Credentials.from_service_account_file(
            config.GCP_SERVICE_ACCOUNT_KEY
        )
        client = bigquery.Client(
            project=config.GCP_PROJECT_ID,
            credentials=credentials,
        )
        print("✓ Connected to BigQuery\n")
    except Exception as exc:
        print(f"✗ ERROR: Failed to connect: {exc}")
        return 1
    
    load_users(client)
    
    print("\n✓ User table loading complete!")
    return 0


if __name__ == "__main__":
    sys.exit(main())

