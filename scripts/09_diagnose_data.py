#!/usr/bin/env python3
"""
Diagnose Data Issues
Checks data quality before running analytics
"""

import sys
from pathlib import Path
from google.cloud import bigquery
from google.oauth2 import service_account

sys.path.append(str(Path(__file__).parent.parent))
import config


def diagnose_data(client: bigquery.Client):
    """Diagnose data quality issues"""
    
    print("=" * 60)
    print("Data Quality Diagnostics")
    print("=" * 60)
    
    # Check preference_documents
    print("\n1. Checking preference_documents...")
    query = f"""
    SELECT 
      platform,
      COUNT(*) as document_count,
      COUNT(DISTINCT user_id) as unique_users
    FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.preference_documents`
    GROUP BY platform
    ORDER BY platform
    """
    
    try:
        results = client.query(query).result()
        print("   Platform | Documents | Unique Users")
        print("   " + "-" * 40)
        for row in results:
            print(f"   {row.platform:10} | {row.document_count:9} | {row.unique_users:13}")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return
    
    # Check preference_summary
    print("\n2. Checking preference_summary...")
    query = f"""
    SELECT 
      platform,
      COUNT(DISTINCT user_id) as users,
      AVG(engagement_score) as avg_engagement,
      AVG(diversity_score) as avg_diversity
    FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.preference_summary`
    GROUP BY platform
    ORDER BY platform
    """
    
    try:
        results = client.query(query).result()
        print("   Platform | Users | Avg Engagement | Avg Diversity")
        print("   " + "-" * 50)
        for row in results:
            print(f"   {row.platform:10} | {row.users:5} | {row.avg_engagement or 0:14.3f} | {row.avg_diversity or 0:12.1f}")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return
    
    # Check for multi-platform users
    print("\n3. Checking multi-platform users...")
    query = f"""
    WITH user_platforms AS (
      SELECT DISTINCT
        user_id,
        platform
      FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.preference_summary`
    ),
    multi_platform AS (
      SELECT
        user_id,
        COUNT(DISTINCT platform) as platform_count,
        ARRAY_AGG(DISTINCT platform ORDER BY platform) as platforms
      FROM user_platforms
      GROUP BY user_id
      HAVING COUNT(DISTINCT platform) >= 2
    )
    SELECT 
      COUNT(*) as multi_platform_count,
      platform_count,
      COUNT(*) as users
    FROM multi_platform
    GROUP BY platform_count
    ORDER BY platform_count
    """
    
    try:
        results = client.query(query).result()
        if results:
            print("   Platform Count | Users")
            print("   " + "-" * 30)
            for row in results:
                print(f"   {row.platform_count:15} | {row.users:5}")
        else:
            print("   ⚠ No multi-platform users found!")
            print("   This will cause analytics to fail.")
            print("\n   Possible causes:")
            print("   - User IDs don't match across platforms")
            print("   - Data not loaded correctly")
            print("   - Need to regenerate synthetic data with consistent user_ids")
    except Exception as e:
        print(f"   ✗ Error: {e}")
    
    # Check category_preferences
    print("\n4. Checking category_preferences...")
    query = f"""
    SELECT 
      platform,
      COUNT(DISTINCT user_id) as users,
      COUNT(DISTINCT category) as unique_categories,
      COUNT(*) as total_preferences
    FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.category_preferences`
    GROUP BY platform
    ORDER BY platform
    """
    
    try:
        results = client.query(query).result()
        print("   Platform | Users | Categories | Total Preferences")
        print("   " + "-" * 50)
        for row in results:
            print(f"   {row.platform:10} | {row.users:5} | {row.unique_categories:10} | {row.total_preferences:17}")
    except Exception as e:
        print(f"   ✗ Error: {e}")
    
    # Check for potential correlations
    print("\n5. Checking potential category correlations...")
    query = f"""
    WITH category_users AS (
      SELECT DISTINCT
        user_id,
        platform,
        category
      FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.category_preferences`
      WHERE preference_score > 0.1
    )
    SELECT 
      s1.platform as source_platform,
      s1.category as source_category,
      s2.platform as target_platform,
      s2.category as target_category,
      COUNT(DISTINCT s1.user_id) as overlap_count
    FROM category_users s1
    INNER JOIN category_users s2
      ON s1.user_id = s2.user_id
      AND s1.platform < s2.platform
    WHERE s1.category != s2.category
    GROUP BY s1.platform, s1.category, s2.platform, s2.category
    HAVING COUNT(DISTINCT s1.user_id) >= 1
    ORDER BY overlap_count DESC
    LIMIT 10
    """
    
    try:
        results = client.query(query).result()
        if results:
            print("   Top 10 potential correlations:")
            print("   " + "-" * 70)
            for row in results:
                print(f"   {row.source_platform} '{row.source_category}' → {row.target_platform} '{row.target_category}': {row.overlap_count} users")
        else:
            print("   ⚠ No potential correlations found!")
            print("   This means no users have preferences on multiple platforms.")
    except Exception as e:
        print(f"   ✗ Error: {e}")
    
    print("\n" + "=" * 60)
    print("Diagnostics complete!")
    print("=" * 60)


def main():
    """Main execution"""
    try:
        credentials = service_account.Credentials.from_service_account_file(
            config.GCP_SERVICE_ACCOUNT_KEY
        )
        client = bigquery.Client(
            project=config.GCP_PROJECT_ID,
            credentials=credentials
        )
    except Exception as e:
        print(f"✗ ERROR: Failed to connect: {e}")
        return 1
    
    diagnose_data(client)
    return 0


if __name__ == "__main__":
    sys.exit(main())

