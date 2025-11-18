#!/usr/bin/env python3
"""
Extract Normalized Tables from Raw Preference Documents

Reads preference_documents and populates:
- preference_summary
- category_preferences  
- user_platform_presence
"""

import json
import sys
from pathlib import Path
from datetime import datetime
from google.cloud import bigquery
from google.oauth2 import service_account

sys.path.append(str(Path(__file__).parent.parent))
import config


def extract_spotify_metrics(data: dict) -> dict:
    """Extract metrics from Spotify preference document"""
    
    metrics = {
        'engagement_score': None,
        'diversity_score': None,
        'activity_level': None,
        'platform_metrics': {}
    }
    
    # Extract from listening_metrics
    if 'listening_metrics' in data:
        lm = data['listening_metrics']
        metrics['diversity_score'] = lm.get('listening_diversity_score')
        metrics['platform_metrics'] = {
            'total_tracks': lm.get('total_tracks_saved'),
            'unique_artists': lm.get('unique_artists'),
            'discovery_rate': lm.get('discovery_rate')
        }
    
    # Extract activity level
    if 'temporal_patterns' in data:
        tp = data['temporal_patterns']
        activity = tp.get('recent_activity_level', 'moderate')
        metrics['activity_level'] = activity
    
    # Calculate engagement score (simplified)
    if metrics['diversity_score']:
        metrics['engagement_score'] = metrics['diversity_score'] / 100.0
    
    # Extract personality traits
    traits = data.get('personality_traits', [])
    
    # Extract top genres as interests
    interests = []
    if 'music_preferences' in data:
        mp = data['music_preferences']
        interests = mp.get('top_genres', [])
    
    return {
        **metrics,
        'personality_traits': traits,
        'primary_interests': interests
    }


def extract_youtube_metrics(data: dict) -> dict:
    """Extract metrics from YouTube preference document"""
    
    metrics = {
        'engagement_score': None,
        'diversity_score': None,
        'activity_level': None,
        'platform_metrics': {}
    }
    
    # Extract from pattern_analysis
    if 'pattern_analysis' in data:
        pa = data['pattern_analysis']
        cd = pa.get('content_diversity_metrics', {})
        metrics['diversity_score'] = cd.get('content_diversity_score', 0) * 100
        metrics['platform_metrics'] = {
            'total_videos': pa.get('watch_frequency_stats', {}).get('total_videos_watched'),
            'unique_channels': pa.get('watch_frequency_stats', {}).get('unique_channels'),
            'shannon_diversity': cd.get('shannon_diversity_index')
        }
    
    # Extract activity level
    if 'pattern_analysis' in data:
        pa = data['pattern_analysis']
        viewing_patterns = pa.get('viewing_patterns', {})
        viewing_pattern = viewing_patterns.get('viewing_pattern', 'casual')
        metrics['activity_level'] = 'high' if viewing_pattern == 'binge_watching' else 'moderate'
    elif 'watch_history_analysis' in data:
        wha = data['watch_history_analysis']
        if 'recent_videos_analysis' in wha:
            rva = wha['recent_videos_analysis']
            viewing_patterns = rva.get('viewing_patterns', {})
            binge_watching = viewing_patterns.get('binge_watching', False)
            metrics['activity_level'] = 'high' if binge_watching else 'moderate'
    else:
        metrics['activity_level'] = 'moderate'
    
    # Calculate engagement score
    if metrics['diversity_score']:
        metrics['engagement_score'] = metrics['diversity_score'] / 100.0
    
    # Extract personality from AI insights
    traits = []
    if 'ai_insights' in data:
        ai = data['ai_insights']
        if 'user_profile_summary' in ai:
            persona = ai['user_profile_summary'].get('persona_type', '')
            traits = [persona] if persona else []
    
    # Extract top categories as interests
    interests = []
    if 'watch_history_analysis' in data:
        wha = data['watch_history_analysis']
        if 'recent_videos_analysis' in wha:
            categories = wha['recent_videos_analysis'].get('content_categories', {})
            interests = list(categories.keys())[:5]
    
    return {
        **metrics,
        'personality_traits': traits,
        'primary_interests': interests
    }


def extract_amazon_metrics(data: dict) -> dict:
    """Extract metrics from Amazon preference document"""
    
    metrics = {
        'engagement_score': None,
        'diversity_score': None,
        'activity_level': None,
        'platform_metrics': {}
    }
    
    # Extract from shopping_metrics
    if 'shopping_metrics' in data:
        sm = data['shopping_metrics']
        metrics['platform_metrics'] = {
            'total_orders': sm.get('total_orders'),
            'wishlist_items': sm.get('wishlist_items'),
            'total_products_interacted': sm.get('total_products_interacted')
        }
    
    # Extract diversity from product_variety
    if 'product_variety' in data:
        pv = data['product_variety']
        vm = pv.get('variety_metrics', {})
        metrics['diversity_score'] = vm.get('variety_score', 0)
    
    # Extract activity level
    if 'shopping_behavior' in data:
        sb = data['shopping_behavior']
        purchase_freq = sb.get('purchase_frequency', 'moderate')
        metrics['activity_level'] = 'high' if purchase_freq in ['daily', 'weekly'] else 'moderate'
    
    # Calculate engagement score (simplified)
    if metrics['diversity_score']:
        metrics['engagement_score'] = metrics['diversity_score'] / 100.0
    
    # Extract personality traits
    traits = data.get('personality_traits', [])
    
    # Extract top categories as interests
    interests = []
    if 'product_preferences' in data:
        pp = data['product_preferences']
        categories = pp.get('product_categories', {})
        interests = list(categories.keys())
    
    return {
        **metrics,
        'personality_traits': traits,
        'primary_interests': interests
    }


def extract_category_preferences(data: dict, platform: str) -> list:
    """Extract category preferences from document"""
    
    categories = []
    
    if platform == 'spotify':
        if 'music_preferences' in data:
            mp = data['music_preferences']
            genres = mp.get('top_genres', [])
            total = len(genres)
            for idx, genre in enumerate(genres[:10]):
                categories.append({
                    'category': genre,
                    'preference_score': (total - idx) / total,
                    'engagement_count': 1,
                    'engagement_percentage': (total - idx) / total * 100,
                    'total_spent': None,
                    'average_value': None
                })
    
    elif platform == 'youtube':
        if 'watch_history_analysis' in data:
            wha = data['watch_history_analysis']
            if 'recent_videos_analysis' in wha:
                content_cats = wha['recent_videos_analysis'].get('content_categories', {})
                total = sum(cat.get('count', 0) for cat in content_cats.values() if isinstance(cat, dict))
                
                for cat_name, cat_data in list(content_cats.items())[:10]:
                    if isinstance(cat_data, dict):
                        count = cat_data.get('count', 0)
                        categories.append({
                            'category': cat_name,
                            'preference_score': count / total if total > 0 else 0,
                            'engagement_count': count,
                            'engagement_percentage': cat_data.get('count_percentage', 0),
                            'total_spent': None,
                            'average_value': None
                        })
    
    elif platform == 'amazon':
        if 'product_preferences' in data:
            pp = data['product_preferences']
            product_cats = pp.get('product_categories', {})
            total = sum(product_cats.values())
            
            for cat_name, count in list(product_cats.items())[:10]:
                categories.append({
                    'category': cat_name,
                    'preference_score': count / total if total > 0 else 0,
                    'engagement_count': count,
                    'engagement_percentage': (count / total * 100) if total > 0 else 0,
                    'total_spent': None,
                    'average_value': None
                })
    
    return categories


def extract_preferences(client: bigquery.Client):
    """Extract preferences from raw documents and insert into normalized tables"""
    
    print("Extracting preferences from raw documents...")
    
    # Query raw documents
    query = f"""
    SELECT 
      document_id,
      user_id,
      platform,
      document_date,
      raw_json,
      created_at,
      updated_at
    FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.preference_documents`
    ORDER BY document_date DESC, platform
    """
    
    results = client.query(query).result()
    
    # Process each document
    preference_summary_rows = []
    category_preference_rows = []
    platform_presence_rows = []
    
    platform_extractors = {
        'spotify': extract_spotify_metrics,
        'youtube': extract_youtube_metrics,
        'amazon': extract_amazon_metrics
    }
    
    for row in results:
        user_id = row.user_id
        platform = row.platform
        document_date = row.document_date
        raw_json_value = row.raw_json

        try:
            if isinstance(raw_json_value, bytes):
                data = json.loads(raw_json_value.decode("utf-8"))
            elif isinstance(raw_json_value, str):
                data = json.loads(raw_json_value)
            elif isinstance(raw_json_value, dict):
                data = raw_json_value
            else:
                data = json.loads(json.dumps(raw_json_value))
        except (TypeError, ValueError) as exc:
            print(f"⚠ Could not parse JSON for {user_id} on {platform}: {exc}")
            continue
        
        # Extract summary metrics
        if platform in platform_extractors:
            metrics = platform_extractors[platform](data)
            
            preference_summary_rows.append({
                'user_id': user_id,
                'platform': platform,
                'document_date': document_date.isoformat(),
                'engagement_score': metrics['engagement_score'],
                'diversity_score': metrics['diversity_score'],
                'activity_level': metrics['activity_level'],
                'platform_metrics': json.dumps(metrics['platform_metrics']),
                'personality_traits': metrics['personality_traits'],
                'primary_interests': metrics['primary_interests'],
                'created_at': row.created_at.isoformat(),
                'updated_at': row.updated_at.isoformat()
            })
            
            # Extract category preferences
            categories = extract_category_preferences(data, platform)
            for cat in categories:
                category_preference_rows.append({
                    'user_id': user_id,
                    'platform': platform,
                    'category': cat['category'],
                    'preference_score': cat['preference_score'],
                    'engagement_count': cat['engagement_count'],
                    'engagement_percentage': cat['engagement_percentage'],
                    'total_spent': cat['total_spent'],
                    'average_value': cat['average_value'],
                    'document_date': document_date.isoformat(),
                    'created_at': datetime.now().isoformat()
                })
            
            # Platform presence
            platform_presence_rows.append({
                'user_id': user_id,
                'platform': platform,
                'is_active': True,
                'last_activity_date': document_date.isoformat(),
                'engagement_level': metrics['activity_level'],
                'latest_document_date': document_date.isoformat(),
                'engagement_score': metrics['engagement_score'],
                'diversity_score': metrics['diversity_score'],
                'created_at': row.created_at.isoformat(),
                'updated_at': row.updated_at.isoformat()
            })
    
    # Insert into BigQuery
    print(f"\nInserting {len(preference_summary_rows)} preference summaries...")
    if preference_summary_rows:
        table_id = f"{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.preference_summary"
        table = client.get_table(table_id)
        errors = client.insert_rows_json(table, preference_summary_rows)
        if errors:
            print(f"⚠ Errors inserting preference_summary: {errors[:3]}")
        else:
            print("✓ Preference summaries inserted")
    
    print(f"\nInserting {len(category_preference_rows)} category preferences...")
    if category_preference_rows:
        table_id = f"{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.category_preferences"
        table = client.get_table(table_id)
        errors = client.insert_rows_json(table, category_preference_rows)
        if errors:
            print(f"⚠ Errors inserting category_preferences: {errors[:3]}")
        else:
            print("✓ Category preferences inserted")
    
    print(f"\nInserting {len(platform_presence_rows)} platform presence records...")
    if platform_presence_rows:
        table_id = f"{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.user_platform_presence"
        table = client.get_table(table_id)
        errors = client.insert_rows_json(table, platform_presence_rows)
        if errors:
            print(f"⚠ Errors inserting user_platform_presence: {errors[:3]}")
        else:
            print("✓ Platform presence records inserted")
    
    print("\n✓ Extraction complete!")


def create_category_mapping(client: bigquery.Client):
    """Create category mapping table"""
    
    print("\nCreating category mapping table...")
    
    query = f"""
    CREATE OR REPLACE TABLE `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.category_mapping` AS
    SELECT * FROM UNNEST([
      -- Indian Entertainment
      STRUCT('spotify' AS platform, 'Bollywood' AS original_category, 'indian_entertainment' AS unified_category, 'Entertainment' AS domain),
      STRUCT('spotify', 'Filmi', 'indian_entertainment', 'Entertainment'),
      STRUCT('spotify', 'Hindi Pop', 'indian_entertainment', 'Entertainment'),
      STRUCT('spotify', 'Desi Pop', 'indian_entertainment', 'Entertainment'),
      STRUCT('youtube', 'drama', 'indian_entertainment', 'Entertainment'),
      STRUCT('youtube', 'bollywood_music', 'indian_entertainment', 'Entertainment'),
      STRUCT('youtube', 'indian_entertainment', 'indian_entertainment', 'Entertainment'),
      
      -- Music
      STRUCT('spotify', 'Pop', 'pop_music', 'Music'),
      STRUCT('spotify', 'Hip Hop', 'urban_music', 'Music'),
      STRUCT('spotify', 'EDM', 'electronic_music', 'Music'),
      STRUCT('youtube', 'music', 'general_music', 'Music'),
      
      -- Fitness & Wellness
      STRUCT('spotify', 'Workout', 'fitness', 'Health & Wellness'),
      STRUCT('spotify', 'Chill', 'wellness', 'Health & Wellness'),
      STRUCT('youtube', 'fitness', 'fitness', 'Health & Wellness'),
      STRUCT('youtube', 'health', 'wellness', 'Health & Wellness'),
      STRUCT('youtube', 'yoga', 'wellness', 'Health & Wellness'),
      STRUCT('youtube', 'cooking', 'lifestyle', 'Health & Wellness'),
      STRUCT('amazon', 'sports_outdoors', 'fitness', 'Health & Wellness'),
      
      -- Gaming & Tech
      STRUCT('spotify', 'Gaming Soundtracks', 'gaming', 'Gaming & Tech'),
      STRUCT('youtube', 'gaming', 'gaming', 'Gaming & Tech'),
      STRUCT('youtube', 'gaming_tutorials', 'gaming', 'Gaming & Tech'),
      STRUCT('youtube', 'technology_updates', 'technology', 'Gaming & Tech'),
      STRUCT('amazon', 'electronics', 'technology', 'Gaming & Tech'),
      
      -- Lifestyle
      STRUCT('youtube', 'travel', 'lifestyle', 'Lifestyle'),
      STRUCT('youtube', 'comedy', 'entertainment', 'Lifestyle'),
      STRUCT('amazon', 'books', 'reading', 'Lifestyle'),
      STRUCT('amazon', 'fashion', 'fashion', 'Lifestyle'),
      STRUCT('amazon', 'beauty', 'beauty', 'Lifestyle'),
      STRUCT('amazon', 'home_kitchen', 'home', 'Lifestyle')
    ])
    """
    
    client.query(query).result()
    print("✓ Category mapping created")


def build_unified_interest_matrix(client: bigquery.Client):
    """Build unified interest matrix with normalized categories"""
    
    print("\nBuilding unified interest matrix...")
    
    # Drop existing table
    drop_query = f"DROP TABLE IF EXISTS `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.unified_interest_matrix`"
    client.query(drop_query).result()
    
    query = f"""
    CREATE TABLE `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.unified_interest_matrix` AS
    WITH mapped_categories AS (
      SELECT 
        cp.user_id,
        cp.platform,
        cp.category as original_category,
        COALESCE(cm.unified_category, cp.category) as unified_category,
        COALESCE(cm.domain, 'Other') as domain,
        cp.preference_score,
        cp.engagement_count
      FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.category_preferences` cp
      LEFT JOIN `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.category_mapping` cm
        ON cp.platform = cm.platform 
        AND cp.category = cm.original_category
    )
    SELECT
      user_id,
      unified_category,
      domain,
      ARRAY_AGG(DISTINCT platform ORDER BY platform) as platforms,
      COUNT(DISTINCT platform) as platform_count,
      AVG(preference_score) as avg_preference_score,
      SUM(engagement_count) as total_engagement_count,
      ARRAY_AGG(STRUCT(platform, original_category, preference_score) 
        ORDER BY preference_score DESC LIMIT 3) as top_original_categories
    FROM mapped_categories
    GROUP BY user_id, unified_category, domain
    HAVING COUNT(DISTINCT platform) >= 1
    ORDER BY user_id, platform_count DESC, avg_preference_score DESC
    """
    
    client.query(query).result()
    print("✓ Unified interest matrix created")
    
    # Show sample
    sample_query = f"""
    SELECT 
      COUNT(*) as total_rows,
      COUNT(DISTINCT user_id) as unique_users,
      COUNT(DISTINCT unified_category) as unique_unified_categories,
      SUM(CASE WHEN platform_count >= 2 THEN 1 ELSE 0 END) as multi_platform_interests
    FROM `{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.unified_interest_matrix`
    """
    
    result = list(client.query(sample_query).result())[0]
    print(f"  - Total rows: {result.total_rows}")
    print(f"  - Unique users: {result.unique_users}")
    print(f"  - Unique unified categories: {result.unique_unified_categories}")
    print(f"  - Multi-platform interests: {result.multi_platform_interests}")


def main():
    """Main execution"""
    print("=" * 60)
    print("Extract Normalized Tables")
    print("=" * 60)
    
    try:
        credentials = service_account.Credentials.from_service_account_file(
            config.GCP_SERVICE_ACCOUNT_KEY
        )
        client = bigquery.Client(
            project=config.GCP_PROJECT_ID,
            credentials=credentials
        )
        print("✓ Connected to BigQuery\n")
    except Exception as e:
        print(f"✗ ERROR: Failed to connect: {e}")
        return 1
    
    # Extract normalized tables from raw documents
    extract_preferences(client)
    
    # Build unified interest matrix with category mapping
    create_category_mapping(client)
    build_unified_interest_matrix(client)
    
    return 0


if __name__ == "__main__":
    sys.exit(main())

