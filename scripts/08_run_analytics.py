#!/usr/bin/env python3
"""
Run Cross-Platform Analytics
Calculates and displays coherence, synergy, and correlation insights
"""

import sys
from pathlib import Path
from datetime import datetime
from google.cloud import bigquery
from google.oauth2 import service_account
import pandas as pd

sys.path.append(str(Path(__file__).parent.parent))
import config


def display_dataframe(title: str, df: pd.DataFrame, description: str = None):
    """Display a formatted dataframe with title"""
    print("\n" + "=" * 80)
    print(f"📊 {title}")
    print("=" * 80)
    if description:
        print(f"{description}\n")
    
    if df.empty:
        print("⚠ No data available")
    else:
        pd.set_option('display.max_columns', None)
        pd.set_option('display.width', None)
        pd.set_option('display.max_colwidth', 50)
        print(df.to_string(index=False))
        print(f"\n({len(df)} rows)")


def analyze_cross_platform_coherence(client: bigquery.Client):
    """Analyze user-level cross-platform coherence"""
    
    print("\n" + "█" * 80)
    print("CROSS-PLATFORM COHERENCE ANALYSIS")
    print("█" * 80)
    
    # Query 1: Multi-platform user coherence
    query = f"""
    WITH user_platforms AS (
      SELECT DISTINCT
        user_id,
        platform,
        engagement_score,
        diversity_score
      FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.preference_summary`
    ),
    user_coherence AS (
      SELECT
        user_id,
        COUNT(DISTINCT platform) as platform_count,
        ARRAY_AGG(DISTINCT platform ORDER BY platform) as platforms,
        AVG(COALESCE(engagement_score, 0)) as avg_engagement,
        AVG(COALESCE(diversity_score, 0)) / 100.0 as coherence_score
      FROM user_platforms
      GROUP BY user_id
      HAVING COUNT(DISTINCT platform) >= 2  -- Only multi-platform users
    )
    SELECT
      user_id,
      platform_count,
      ARRAY_TO_STRING(platforms, ', ') as platforms,
      ROUND(coherence_score, 3) as coherence_score,
      ROUND(avg_engagement, 3) as avg_engagement
    FROM user_coherence
    ORDER BY coherence_score DESC, platform_count DESC
    """
    
    try:
        df = client.query(query).to_dataframe()
        display_dataframe(
            "Multi-Platform User Coherence",
            df,
            "Users active on 2+ platforms with their coherence scores"
        )
        
        # Summary statistics
        if not df.empty:
            summary_query = f"""
            WITH user_platforms AS (
              SELECT DISTINCT user_id, platform
              FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.preference_summary`
            ),
            user_coherence AS (
              SELECT
                user_id,
                COUNT(DISTINCT platform) as platform_count
              FROM user_platforms
              GROUP BY user_id
            )
            SELECT
              platform_count,
              COUNT(*) as user_count,
              ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 2) as percentage
            FROM user_coherence
            GROUP BY platform_count
            ORDER BY platform_count DESC
            """
            summary_df = client.query(summary_query).to_dataframe()
            display_dataframe(
                "Platform Distribution Summary",
                summary_df,
                "How many users are on 1, 2, or 3 platforms"
            )
            
    except Exception as e:
        print(f"✗ Error analyzing coherence: {e}")


def analyze_platform_synergy(client: bigquery.Client):
    """Analyze platform synergy and overlap"""
    
    print("\n" + "█" * 80)
    print("PLATFORM SYNERGY ANALYSIS")
    print("█" * 80)
    
    # Query 1: Platform reach
    reach_query = f"""
    SELECT
      platform,
      COUNT(DISTINCT user_id) as user_count,
      ROUND(AVG(engagement_score), 3) as avg_engagement,
      ROUND(AVG(diversity_score), 2) as avg_diversity
    FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.user_platform_presence`
    WHERE is_active = TRUE
    GROUP BY platform
    ORDER BY user_count DESC
    """
    
    try:
        reach_df = client.query(reach_query).to_dataframe()
        display_dataframe(
            "Platform Reach & Engagement",
            reach_df,
            "Total reach and average engagement per platform"
        )
        
        # Query 2: Platform overlap
        overlap_query = f"""
        SELECT
          p1.platform as platform1,
          p2.platform as platform2,
          COUNT(DISTINCT p1.user_id) as overlap_users,
          ROUND(COUNT(DISTINCT p1.user_id) * 100.0 / 
            (SELECT COUNT(DISTINCT user_id) 
             FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.user_platform_presence`
             WHERE platform = p1.platform), 2) as pct_of_platform1,
          ROUND(COUNT(DISTINCT p1.user_id) * 100.0 / 
            (SELECT COUNT(DISTINCT user_id) 
             FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.user_platform_presence`
             WHERE platform = p2.platform), 2) as pct_of_platform2
        FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.user_platform_presence` p1
        INNER JOIN `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.user_platform_presence` p2
          ON p1.user_id = p2.user_id
          AND p1.platform < p2.platform
        WHERE p1.is_active = TRUE AND p2.is_active = TRUE
        GROUP BY p1.platform, p2.platform
        ORDER BY overlap_users DESC
        """
        
        overlap_df = client.query(overlap_query).to_dataframe()
        display_dataframe(
            "Platform Overlap Analysis",
            overlap_df,
            "How many users are present on multiple platforms"
        )
        
        # Query 3: Media Mix Recommendation
        if not reach_df.empty:
            total_reach = reach_df['user_count'].sum()
            reach_df['recommended_budget_pct'] = (reach_df['user_count'] / total_reach * 100).round(2)
            
            print("\n" + "=" * 80)
            print("📊 Media Mix Recommendation")
            print("=" * 80)
            print("Recommended budget allocation based on reach:\n")
            for _, row in reach_df.iterrows():
                print(f"  {row['platform']:10} → {row['recommended_budget_pct']:5.2f}% "
                      f"(Reach: {row['user_count']:,} users, Engagement: {row['avg_engagement']:.3f})")
            
    except Exception as e:
        print(f"✗ Error analyzing synergy: {e}")


def analyze_category_correlation(client: bigquery.Client):
    """Analyze category correlations across platforms"""
    
    print("\n" + "█" * 80)
    print("CATEGORY CORRELATION ANALYSIS")
    print("█" * 80)
    
    query = f"""
    WITH category_users AS (
      SELECT DISTINCT
        user_id,
        platform,
        category
      FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.category_preferences`
      WHERE preference_score > 0.1  -- Only meaningful preferences
    ),
    correlations AS (
      SELECT
        s1.platform as source_platform,
        s1.category as source_category,
        s2.platform as target_platform,
        s2.category as target_category,
        COUNT(DISTINCT s1.user_id) as overlap_count,
        COUNT(DISTINCT s1.user_id) * 1.0 / NULLIF(
          (SELECT COUNT(DISTINCT user_id) FROM category_users 
           WHERE platform = s1.platform AND category = s1.category), 0
        ) as correlation_strength
      FROM category_users s1
      INNER JOIN category_users s2
        ON s1.user_id = s2.user_id
        AND s1.platform < s2.platform  -- Avoid duplicates
      WHERE s1.category != s2.category  -- Different categories
      GROUP BY s1.platform, s1.category, s2.platform, s2.category
      HAVING COUNT(DISTINCT s1.user_id) >= 2  -- At least 2 users
    )
    SELECT
      source_platform,
      source_category,
      target_platform,
      target_category,
      overlap_count as users_with_both,
      ROUND(correlation_strength * 100, 2) as correlation_pct
    FROM correlations
    ORDER BY correlation_strength DESC
    LIMIT 30
    """
    
    try:
        df = client.query(query).to_dataframe()
        display_dataframe(
            "Top Category Correlations",
            df,
            "Categories that tend to appear together across platforms"
        )
        
        # Content-to-Commerce pipeline analysis
        commerce_query = f"""
        WITH category_users AS (
          SELECT DISTINCT user_id, platform, category
          FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.category_preferences`
          WHERE preference_score > 0.1
        )
        SELECT
          s.platform as content_platform,
          s.category as content_category,
          a.category as amazon_category,
          COUNT(DISTINCT s.user_id) as users,
          ROUND(COUNT(DISTINCT s.user_id) * 100.0 / 
            (SELECT COUNT(DISTINCT user_id) FROM category_users 
             WHERE platform = s.platform AND category = s.category), 2) as conversion_rate
        FROM category_users s
        INNER JOIN category_users a
          ON s.user_id = a.user_id
          AND a.platform = 'amazon'
        WHERE s.platform IN ('spotify', 'youtube')
        GROUP BY s.platform, s.category, a.category
        HAVING COUNT(DISTINCT s.user_id) >= 2
        ORDER BY users DESC
        LIMIT 20
        """
        
        commerce_df = client.query(commerce_query).to_dataframe()
        display_dataframe(
            "Content-to-Commerce Pipeline",
            commerce_df,
            "Content preferences (Spotify/YouTube) → Amazon purchases"
        )
        
    except Exception as e:
        print(f"✗ Error analyzing correlations: {e}")


def analyze_interest_overlap(client: bigquery.Client):
    """Analyze shared interests across platforms"""
    
    print("\n" + "█" * 80)
    print("CROSS-PLATFORM INTEREST ANALYSIS")
    print("█" * 80)
    
    # Check if unified_interest_matrix exists
    check_query = f"""
    SELECT COUNT(*) as count
    FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.__TABLES_SUMMARY__`
    WHERE table_id = 'unified_interest_matrix'
    """
    
    try:
        result = list(client.query(check_query).result())
        has_unified = result[0].count > 0 if result else False
    except:
        has_unified = False
    
    if has_unified:
        # Use unified interest matrix (normalized categories)
        query = f"""
        SELECT 
          unified_category,
          domain,
          platform_count,
          ARRAY_TO_STRING(platforms, ', ') as platforms,
          COUNT(DISTINCT user_id) as user_count,
          ROUND(AVG(avg_preference_score), 3) as avg_preference_score,
          SUM(total_engagement_count) as total_engagement
        FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.unified_interest_matrix`
        WHERE platform_count >= 2  -- Multi-platform interests only
        GROUP BY unified_category, domain, platform_count, platforms
        ORDER BY user_count DESC, platform_count DESC
        LIMIT 25
        """
        
        try:
            df = client.query(query).to_dataframe()
            display_dataframe(
                "Multi-Platform Interests (Unified Categories)",
                df,
                "Interests mapped to unified categories across platforms"
            )
            
            # Show domain summary
            domain_query = f"""
            SELECT 
              domain,
              COUNT(DISTINCT user_id) as total_users,
              COUNT(DISTINCT unified_category) as interest_count,
              ROUND(AVG(CASE WHEN platform_count >= 2 THEN 1.0 ELSE 0.0 END) * 100, 1) as multi_platform_pct
            FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.unified_interest_matrix`
            GROUP BY domain
            ORDER BY total_users DESC
            """
            
            domain_df = client.query(domain_query).to_dataframe()
            display_dataframe(
                "Interest Domain Summary",
                domain_df,
                "User distribution across interest domains"
            )
            
        except Exception as e:
            print(f"✗ Error analyzing unified interests: {e}")
    else:
        # Fallback: Show message about running the mapping script
        print("\n" + "=" * 80)
        print("⚠ Unified Interest Matrix Not Found")
        print("=" * 80)
        print("\nTo enable cross-platform interest analysis with normalized categories:")
        print("  1. Run: python scripts/utilities/build_unified_interest_matrix.py")
        print("  2. Re-run this analytics script")
        print("\nThis will map platform-specific categories to unified concepts,")
        print("enabling meaningful cross-platform interest analysis.")
        print("\nExample mappings:")
        print("  - Spotify 'Bollywood' + YouTube 'drama' → 'indian_entertainment'")
        print("  - Spotify 'Workout' + YouTube 'fitness' → 'fitness'")
        print("  - YouTube 'gaming' + Spotify 'Gaming Soundtracks' → 'gaming'")


def main():
    """Main execution"""
    print("=" * 80)
    print("CROSS-PLATFORM ANALYTICS REPORT")
    print("=" * 80)
    print(f"Project: {config.GCP_PROJECT_ID}")
    print(f"Dataset: {config.GCP_DATASET_ID}")
    print(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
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
    
    # Run all analytics
    analyze_cross_platform_coherence(client)
    analyze_platform_synergy(client)
    analyze_category_correlation(client)
    analyze_interest_overlap(client)
    
    print("\n" + "=" * 80)
    print("✓ Analytics Report Complete!")
    print("=" * 80)
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
