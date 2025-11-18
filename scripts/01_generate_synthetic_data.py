#!/usr/bin/env python3
"""
Generate Synthetic Preference Data
Creates realistic preference JSON files for Spotify, YouTube, and Amazon
with cross-platform correlations for testing analytics
"""

import json
import random
from datetime import datetime, timedelta
from pathlib import Path
import sys

# ============================================================================
# Configuration
# ============================================================================
NUM_USERS = 100  # Total users to generate
MULTI_PLATFORM_RATIO = 0.65  # 65% of users on multiple platforms
OUTPUT_DIR = Path(__file__).parent.parent / 'data' / 'synthetic'
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ============================================================================
# User Segments (for realistic correlations)
# ============================================================================
SEGMENTS = {
    'bollywood_enthusiast': {
        'spotify': {
            'genres': ['Bollywood', 'Hindi Pop', 'Filmi', 'Desi Pop'],
            'artists': ['Shreya Ghoshal', 'Arijit Singh', 'Udit Narayan', 'Lata Mangeshkar', 'Kishore Kumar'],
            'moods': ['Romantic', 'Upbeat', 'Nostalgic'],
            'diversity_range': (60, 85)
        },
        'youtube': {
            'categories': ['indian_entertainment', 'bollywood_music', 'drama', 'indian_cooking'],
            'channels': ['T-Series', 'Sony Music India', 'Zee Music Company'],
            'diversity_range': (50, 70)
        },
        'amazon': {
            'categories': ['fashion', 'beauty', 'home_kitchen', 'books'],
            'brands': ['H&M', 'Lakme', 'Prestige', 'Penguin'],
            'diversity_range': (55, 75)
        },
        'probability': 0.25  # 25% of users
    },
    'gaming_tech': {
        'spotify': {
            'genres': ['Electronic', 'Hip Hop', 'Gaming Soundtracks', 'EDM'],
            'artists': ['The Weeknd', 'Dua Lipa', 'Marshmello', 'Alan Walker'],
            'moods': ['Energetic', 'Upbeat', 'Focused'],
            'diversity_range': (70, 95)
        },
        'youtube': {
            'categories': ['gaming', 'technology_updates', 'tech_reviews', 'gaming_tutorials'],
            'channels': ['Marques Brownlee', 'Linus Tech Tips', 'Gaming Channels'],
            'diversity_range': (60, 80)
        },
        'amazon': {
            'categories': ['electronics', 'gaming_accessories', 'computers', 'mobile_accessories'],
            'brands': ['Logitech', 'Sony', 'JBL', 'HyperX'],
            'diversity_range': (65, 85)
        },
        'probability': 0.20  # 20% of users
    },
    'fitness_wellness': {
        'spotify': {
            'genres': ['Pop', 'Electronic', 'Workout', 'Chill'],
            'artists': ['Ed Sheeran', 'Taylor Swift', 'Calvin Harris', 'The Chainsmokers'],
            'moods': ['Energetic', 'Motivational', 'Relaxed'],
            'diversity_range': (65, 90)
        },
        'youtube': {
            'categories': ['fitness', 'health', 'yoga', 'cooking'],
            'channels': ['Fitness Channels', 'Yoga Channels', 'Cooking Channels'],
            'diversity_range': (55, 75)
        },
        'amazon': {
            'categories': ['sports_outdoors', 'beauty', 'health_personal_care', 'home_kitchen'],
            'brands': ['Nike', 'Adidas', 'Himalaya', 'Decathlon'],
            'diversity_range': (60, 80)
        },
        'probability': 0.15  # 15% of users
    },
    'eclectic_explorer': {
        'spotify': {
            'genres': ['Pop', 'Rock', 'Hip Hop', 'Jazz', 'Classical', 'World Music'],
            'artists': ['Various Artists'],
            'moods': ['Varied'],
            'diversity_range': (85, 100)
        },
        'youtube': {
            'categories': ['education', 'documentaries', 'travel', 'music', 'comedy'],
            'channels': ['Various'],
            'diversity_range': (75, 95)
        },
        'amazon': {
            'categories': ['books', 'electronics', 'fashion', 'home_kitchen', 'sports_outdoors'],
            'brands': ['Various'],
            'diversity_range': (70, 90)
        },
        'probability': 0.40  # 40% of users (default)
    }
}


# ============================================================================
# Helper Functions
# ============================================================================
def select_segment():
    """Randomly select a user segment based on probabilities"""
    rand = random.random()
    cumulative = 0
    for segment_name, segment_data in SEGMENTS.items():
        cumulative += segment_data['probability']
        if rand <= cumulative:
            return segment_name, segment_data
    return 'eclectic_explorer', SEGMENTS['eclectic_explorer']


def generate_spotify_preference(user_id, segment_data, base_date):
    """Generate Spotify preference document"""
    
    spotify_data = segment_data['spotify']
    diversity = random.uniform(*spotify_data['diversity_range'])
    
    # Generate top artists
    num_artists = random.randint(8, 15)
    top_artists = []
    total_tracks = random.randint(40, 80)
    
    for i in range(min(num_artists, len(spotify_data['artists']))):
        tracks = random.randint(1, 8)
        top_artists.append({
            "artist_name": spotify_data['artists'][i % len(spotify_data['artists'])],
            "spotify_uri": f"spotify:artist:{random.randint(1000000, 9999999)}",
            "tracks_in_library": tracks,
            "library_percentage": round((tracks / total_tracks) * 100, 1),
            "average_popularity_score": random.uniform(40, 85),
            "average_song_duration_minutes": round(random.uniform(3.0, 5.5), 2),
            "explicit_tracks_count": random.randint(0, tracks // 2),
            "explicit_content_percentage": round((random.randint(0, tracks // 2) / tracks * 100) if tracks > 0 else 0, 1)
        })
    
    # Calculate totals
    unique_artists = len(top_artists) + random.randint(50, 100)
    unique_albums = total_tracks
    
    # Music era preference
    era_pref = {
        "2020s": random.uniform(50, 75),
        "2010s": random.uniform(15, 30),
        "2000s": random.uniform(5, 15),
        "1990s": random.uniform(2, 8),
        "pre-1980s": random.uniform(0, 5)
    }
    # Normalize to 100%
    total = sum(era_pref.values())
    era_pref = {k: round(v / total * 100, 1) for k, v in era_pref.items()}
    
    doc = {
        "user_id": f"user_{user_id}",  # Use consistent base user_id
        "platform": "spotify",
        "created_at": base_date.isoformat(),
        "updated_at": base_date.isoformat(),
        "profile": {
            "display_name": "*********",
            "user_id": f"spotify_user_{random.randint(100000, 999999)}",
            "follower_count": random.randint(0, 500),
            "spotify_uri": f"spotify:user:{random.randint(100000, 999999)}"
        },
        "raw_data_summary": {
            "total_tracks": total_tracks,
            "unique_artists": unique_artists,
            "unique_albums": unique_albums,
            "total_playlists": random.randint(3, 10),
            "data_completeness": {
                "popularity_available": total_tracks,
                "preview_urls_available": total_tracks - random.randint(0, 5),
                "isrc_codes_available": total_tracks,
                "release_dates_available": total_tracks
            },
            "data_quality": "high"
        },
        "listening_metrics": {
            "total_tracks_saved": total_tracks,
            "unique_artists": unique_artists,
            "unique_albums": unique_albums,
            "total_playlists": random.randint(3, 10),
            "listening_diversity_score": round(diversity, 1),
            "discovery_rate": round(random.uniform(0, 0.3), 2),
            "mainstream_vs_niche_ratio": round(random.uniform(0.4, 0.7), 2),
            "explicit_content_ratio": round(random.uniform(0.1, 0.3), 2)
        },
        "music_preferences": {
            "top_artists": top_artists[:10],  # Top 10
            "top_genres": spotify_data['genres'],
            "favorite_moods": spotify_data['moods'],
            "song_length_preference": random.choice(["short", "medium", "long"]),
            "popularity_preference": random.choice(["mainstream", "balanced", "niche"]),
            "explicit_content_preference": random.choice(["none", "occasional", "frequent"]),
            "collaboration_preference": random.choice(["solo", "mixed", "collaborations"])
        },
        "temporal_patterns": {
            "library_age_months": round(random.uniform(3, 24), 1),
            "discovery_frequency": random.choice(["daily", "weekly", "monthly", "sporadic"]),
            "peak_discovery_periods": [
                f"Peak month: {random.choice(['2024-06', '2024-07', '2024-08', '2024-09'])}",
                f"Favorite day: {random.choice(['Saturday', 'Sunday', 'Friday'])}"
            ],
            "music_era_preference": era_pref,
            "save_consistency": random.choice(["consistent", "sporadic", "regular"]),
            "recent_activity_level": random.choice(["low", "moderate", "high"])
        },
        "behavioral_insights": {
            "artist_loyalty_score": round(random.uniform(30, 60), 1),
            "playlist_creation_behavior": random.choice(["curator", "collector", "minimal"]),
            "music_discovery_approach": random.choice(["balanced", "explorer", "mainstream"]),
            "collection_building_style": random.choice(["slow", "gradual", "rapid"])
        },
        "taste_profile": {
            "music_sophistication": random.choice(["mainstream", "balanced", "sophisticated"]),
            "genre_diversity": random.choice(["focused", "balanced", "eclectic"]),
            "artist_dedication": random.choice(["loyal", "balanced", "explorer"]),
            "release_date_preference": random.choice(["current", "balanced", "vintage"]),
            "audio_preferences": {
                "average_popularity": round(random.uniform(45, 75), 2),
                "popularity_variance": round(random.uniform(10, 20), 1)
            },
            "listening_personality": "Balanced balanced"
        },
        "ai_insights": {
            "music_taste_analysis": f"User demonstrates preference for {spotify_data['genres'][0]} music with {diversity:.0f}% diversity.",
            "personality_profile": f"User shows {random.choice(['balanced', 'exploratory', 'focused'])} listening behavior.",
            "listening_behavior_insights": "Active music listener with moderate engagement.",
            "predicted_genres": spotify_data['genres'],
            "predicted_moods": spotify_data['moods']
        },
        "personality_traits": random.sample([
            "Culturally Connected", "Trend-Aware", "Balanced", "Open-Minded", 
            "Expressive", "Explorer", "Focused", "Sophisticated"
        ], k=random.randint(3, 5)),
        "summary": f"User with {diversity:.0f}% diversity score, preference for {spotify_data['genres'][0]} music."
    }
    
    return doc


def generate_youtube_preference(user_id, segment_data, base_date):
    """Generate YouTube preference document"""
    
    youtube_data = segment_data['youtube']
    diversity = random.uniform(*youtube_data['diversity_range'])
    
    # Generate content categories
    categories = youtube_data['categories']
    num_categories = random.randint(5, 10)
    selected_categories = random.sample(categories, min(num_categories, len(categories)))
    
    # Add some random categories
    all_categories = [
        'gaming', 'technology_updates', 'tech_reviews', 'indian_entertainment',
        'bollywood_music', 'fitness', 'health', 'cooking', 'travel', 'education',
        'comedy', 'music', 'drama', 'sports', 'news', 'mukbang_asmr'
    ]
    additional = random.sample([c for c in all_categories if c not in selected_categories], 
                               k=random.randint(2, 5))
    selected_categories.extend(additional)
    
    total_videos = random.randint(50, 200)
    content_categories = {}
    remaining_pct = 100.0
    
    for i, cat in enumerate(selected_categories):
        if i == len(selected_categories) - 1:
            pct = remaining_pct
        else:
            pct = random.uniform(5, 30)
            remaining_pct -= pct
        count = int(total_videos * pct / 100)
        content_categories[cat] = {
            "count": count,
            "count_percentage": round(pct, 2),
            "reasoning": f"User shows interest in {cat} content."
        }
    
    # Generate channel preferences
    num_channels = random.randint(5, 15)
    channel_preferences = {}
    for i in range(num_channels):
        channel_name = f"Channel_{random.randint(1, 100)}"
        channel_preferences[channel_name] = {
            "watch_count": random.randint(2, 20),
            "preference_score": round(random.uniform(0.5, 0.9), 2),
            "content_types": random.sample(selected_categories, k=random.randint(1, 3)),
            "engagement_level": random.choice(["low", "medium", "high"])
        }
    
    doc = {
        "user_id": f"user_{user_id}",  # Use consistent base user_id
        "profile": {
            "email": "********@gmail.com",
            "user_id": f"user_{user_id}",
            "display_name": None,
            "channel_url": None,
            "created_at": base_date.isoformat()
        },
        "watch_history_analysis": {
            "recent_videos_analysis": {
                "content_categories": content_categories,
                "channel_preferences": channel_preferences,
                "viewing_patterns": {
                    "binge_watching": random.choice([True, False]),
                    "preferred_duration": random.choice(["short", "medium", "long"]),
                    "discovery_method": random.choice(["recommendations", "subscriptions", "search"]),
                    "content_series_preference": random.choice(["yes", "no"])
                },
                "immediate_insights": [
                    f"Strong preference for {selected_categories[0]} content.",
                    f"Active viewer with {diversity:.0f}% content diversity."
                ]
            }
        },
        "pattern_analysis": {
            "watch_frequency_stats": {
                "total_videos_watched": total_videos,
                "unique_channels": num_channels + random.randint(10, 50),
                "average_watch_frequency": random.choice(["daily", "weekly", "sporadic"])
            },
            "content_diversity_metrics": {
                "content_diversity_score": round(diversity / 100, 2),
                "shannon_diversity_index": round(random.uniform(2.0, 3.5), 2),
                "category_count": len(selected_categories)
            },
            "viewing_patterns": {
                "viewing_pattern": random.choice(["casual", "regular", "binge_watching"]),
                "content_evolution": random.choice(["stable", "expanding", "narrowing"])
            }
        },
        "subscription_analysis": {
            "subscription_preferences": {
                "total_subscriptions": num_channels,
                "diversity_score": round(diversity / 100, 2),
                "top_categories": selected_categories[:5],
                "loyalty_patterns": random.choice(["low", "medium", "high"])
            }
        },
        "ai_insights": {
            "user_profile_summary": {
                "persona_type": random.choice(["Explorer", "Focused Viewer", "Casual Watcher"]),
                "content_preferences": selected_categories[:5]
            }
        }
    }
    
    return doc


def generate_amazon_preference(user_id, segment_data, base_date):
    """Generate Amazon preference document"""
    
    amazon_data = segment_data['amazon']
    diversity = random.uniform(*amazon_data['diversity_range'])
    
    # Generate product categories
    categories = amazon_data['categories']
    num_categories = random.randint(4, 8)
    selected_categories = random.sample(categories, min(num_categories, len(categories)))
    
    # Add some common categories
    all_categories = [
        'electronics', 'fashion', 'beauty', 'home_kitchen', 'sports_outdoors',
        'books', 'gaming_accessories', 'mobile_accessories', 'health_personal_care',
        'computers', 'toys_games', 'automotive'
    ]
    additional = random.sample([c for c in all_categories if c not in selected_categories],
                               k=random.randint(2, 4))
    selected_categories.extend(additional)
    
    total_orders = random.randint(10, 50)
    product_categories = {}
    total_spent = 0
    
    for cat in selected_categories:
        orders = random.randint(1, 15)
        avg_price = random.uniform(50, 500)
        spent = orders * avg_price
        product_categories[cat] = orders
        total_spent += spent
    
    # Generate top ordered products
    top_products = []
    for i in range(random.randint(3, 8)):
        top_products.append({
            "product_title": f"Product {random.choice(selected_categories)} {i+1}",
            "times_ordered": random.randint(1, 5)
        })
    
    doc = {
        "user_id": f"user_{user_id}",  # Use consistent base user_id
        "platform": "amazon",
        "created_at": base_date.isoformat(),
        "updated_at": base_date.isoformat(),
        "profile": {
            "email": "********@gmail.com",
            "user_id": f"amazon_user_{random.randint(100000, 999999)}"
        },
        "raw_data_summary": {
            "total_orders": total_orders,
            "wishlist_items": random.randint(5, 30),
            "browsing_items": random.randint(10, 50),
            "data_quality": "high"
        },
        "shopping_overview": {
            "order_summary": {
                "total_orders": total_orders
            },
            "shopping_activity": {
                "wishlist_items": random.randint(5, 30),
                "browsing_items": random.randint(10, 50),
                "total_products_interacted": total_orders + random.randint(10, 40)
            },
            "wishlist_value": {
                "total_wishlist_value": round(random.uniform(500, 3000), 2),
                "average_wishlist_price": round(random.uniform(100, 500), 2)
            }
        },
        "shopping_metrics": {
            "total_orders": total_orders,
            "wishlist_items": random.randint(5, 30),
            "browsing_items": random.randint(10, 50),
            "total_products_interacted": total_orders + random.randint(10, 40),
            "estimated_wishlist_value": round(random.uniform(500, 3000), 2),
            "average_wishlist_price": round(random.uniform(100, 500), 2)
        },
        "product_preferences": {
            "top_ordered_products": top_products,
            "product_categories": product_categories,
            "repeat_purchases": random.randint(1, 5)
        },
        "product_variety": {
            "variety_metrics": {
                "variety_score": round(diversity, 1),
                "category_count": len(selected_categories),
                "brand_diversity": round(random.uniform(50, 90), 1)
            }
        },
        "shopping_behavior": {
            "purchase_frequency": random.choice(["daily", "weekly", "bi-weekly", "monthly"]),
            "browsing_vs_buying_ratio": round(random.uniform(0.3, 0.6), 2),
            "research_depth": random.choice(["low", "moderate", "high"]),
            "decision_speed": random.choice(["impulse", "considered", "researched"]),
            "mobile_vs_desktop_preference": random.choice(["mobile", "desktop", "balanced"]),
            "price_sensitivity": random.choice(["low", "moderate", "high"])
        },
        "personality_traits": random.sample([
            "Value-Conscious", "Quality-Seeker", "Explorer", "Brand-Loyal",
            "Impulse-Buyer", "Researcher", "Trend-Follower"
        ], k=random.randint(3, 5))
    }
    
    return doc


# ============================================================================
# Main Generation Function
# ============================================================================
def generate_all_preferences():
    """Generate synthetic preference data for all users"""
    
    print("=" * 60)
    print("Generating Synthetic Preference Data")
    print("=" * 60)
    print(f"Users to generate: {NUM_USERS}")
    print(f"Multi-platform ratio: {MULTI_PLATFORM_RATIO * 100}%")
    print(f"Output directory: {OUTPUT_DIR}\n")
    
    base_date = datetime.now() - timedelta(days=random.randint(0, 30))
    
    # Track which users are on which platforms
    user_platforms = {}
    
    for user_id in range(1, NUM_USERS + 1):
        # Select segment
        segment_name, segment_data = select_segment()
        
        # Determine which platforms this user is on
        platforms = []
        if random.random() < MULTI_PLATFORM_RATIO:
            # Multi-platform user
            num_platforms = random.choices([2, 3], weights=[0.6, 0.4])[0]
            platforms = random.sample(['spotify', 'youtube', 'amazon'], k=num_platforms)
        else:
            # Single platform user
            platforms = [random.choice(['spotify', 'youtube', 'amazon'])]
        
        user_platforms[user_id] = platforms
        
        # Generate preferences for each platform
        for platform in platforms:
            if platform == 'spotify':
                doc = generate_spotify_preference(user_id, segment_data, base_date)
            elif platform == 'youtube':
                doc = generate_youtube_preference(user_id, segment_data, base_date)
            elif platform == 'amazon':
                doc = generate_amazon_preference(user_id, segment_data, base_date)
            
            # Save to file (use platform prefix in filename, not user_id)
            filename = f"{platform}_preferences_{platform}_{doc['user_id']}_{base_date.strftime('%Y%m%d')}_{random.randint(100000, 999999)}.json"
            filepath = OUTPUT_DIR / filename
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(doc, f, indent=2, ensure_ascii=False)
            
            print(f"✓ Generated {platform} preference for user_{user_id} ({segment_name})")
    
    # Print summary
    print("\n" + "=" * 60)
    print("Generation Summary")
    print("=" * 60)
    
    platform_counts = {'spotify': 0, 'youtube': 0, 'amazon': 0}
    multi_platform_count = 0
    
    for user_id, platforms in user_platforms.items():
        for platform in platforms:
            platform_counts[platform] += 1
        if len(platforms) > 1:
            multi_platform_count += 1
    
    print(f"Spotify users: {platform_counts['spotify']}")
    print(f"YouTube users: {platform_counts['youtube']}")
    print(f"Amazon users: {platform_counts['amazon']}")
    print(f"Multi-platform users: {multi_platform_count}")
    print(f"\nFiles generated: {len(list(OUTPUT_DIR.glob('*.json')))}")
    print(f"Output directory: {OUTPUT_DIR}")
    print("\n✓ Generation complete!")
    print("\nNext steps:")
    print("1. Copy generated files to data/ directory")
    print("2. Run: python scripts/02_load_preference_documents.py")
    print("3. Run: python scripts/03_extract_preferences.py")
    print("4. Run: python scripts/04_run_analytics.py")


if __name__ == "__main__":
    generate_all_preferences()

