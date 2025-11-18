#!/usr/bin/env python3
"""
Build Derived Feature Tables

Creates derived analytical tables from normalized data:
- user_interest_matrix (aggregated interests across platforms)
- user_profile_master (unified user profile with demographics)
- platform_audience_summary (platform-level aggregates)
"""

import sys
from pathlib import Path
from google.cloud import bigquery
from google.oauth2 import service_account

sys.path.append(str(Path(__file__).parent.parent))
import config


def build_user_interest_matrix(client: bigquery.Client) -> None:
    """Aggregate category preferences into unified interest matrix."""
    table_id = f"{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.user_interest_matrix"
    
    print(f"Building {table_id.split('.')[-1]}...")
    
    # Drop table if exists to avoid partitioning spec conflicts
    drop_query = f"DROP TABLE IF EXISTS `{table_id}`"
    client.query(drop_query).result()
    
    query = f"""
    CREATE TABLE `{table_id}` AS
    SELECT
      user_id,
      category AS interest,
      ARRAY_AGG(DISTINCT platform ORDER BY platform) AS platforms,
      AVG(preference_score) AS overall_interest_score,
      SUM(engagement_count) AS total_engagement_count,
      MAX(document_date) AS last_document_date
    FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.category_preferences`
    GROUP BY user_id, interest
    """
    
    client.query(query).result()
    print(f"✓ Built user_interest_matrix")


def build_user_profile_master(client: bigquery.Client) -> None:
    """Create unified user profile joining demographics with preference metrics."""
    table_id = f"{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.user_profile_master"
    
    print(f"Building {table_id.split('.')[-1]}...")
    
    # Drop table if exists to avoid partitioning spec conflicts
    drop_query = f"DROP TABLE IF EXISTS `{table_id}`"
    client.query(drop_query).result()
    
    query = f"""
    CREATE TABLE `{table_id}` AS
    WITH per_user AS (
      SELECT
        user_id,
        ARRAY_AGG(DISTINCT platform ORDER BY platform) AS platforms,
        AVG(engagement_score) AS avg_engagement_score,
        AVG(diversity_score) AS avg_diversity_score,
        ARRAY_CONCAT_AGG(personality_traits) AS all_traits,
        ARRAY_CONCAT_AGG(primary_interests) AS all_interests
      FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.preference_summary`
      GROUP BY user_id
    )
    SELECT
      u.user_id,
      u.age,
      u.city,
      u.country,
      u.gender,
      u.income_bucket,
      p.platforms,
      p.avg_engagement_score,
      p.avg_diversity_score,
      ARRAY(
        SELECT DISTINCT t
        FROM UNNEST(p.all_traits) AS t
        ORDER BY t
      ) AS personality_traits,
      ARRAY(
        SELECT DISTINCT i
        FROM UNNEST(p.all_interests) AS i
        ORDER BY i
      ) AS interests
    FROM per_user p
    LEFT JOIN `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.users` u
      USING (user_id)
    """
    
    client.query(query).result()
    print(f"✓ Built user_profile_master")


def build_platform_audience_summary(client: bigquery.Client) -> None:
    """Aggregate platform-level audience metrics."""
    table_id = f"{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.platform_audience_summary"
    
    print(f"Building {table_id.split('.')[-1]}...")
    
    # Drop table if exists to avoid partitioning spec conflicts
    drop_query = f"DROP TABLE IF EXISTS `{table_id}`"
    client.query(drop_query).result()
    
    query = f"""
    CREATE TABLE `{table_id}` AS
    SELECT
      platform,
      COUNT(DISTINCT user_id) AS user_count,
      AVG(engagement_score) AS avg_engagement_score,
      AVG(diversity_score) AS avg_diversity_score,
      CURRENT_TIMESTAMP() AS calculated_at
    FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.preference_summary`
    GROUP BY platform
    """
    
    client.query(query).result()
    print(f"✓ Built platform_audience_summary")


def main() -> int:
    print("=" * 60)
    print("Build Derived Feature Tables")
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
    
    build_user_interest_matrix(client)
    build_user_profile_master(client)
    build_platform_audience_summary(client)
    
    print("\n✓ Derived tables build complete!")
    return 0


if __name__ == "__main__":
    sys.exit(main())

