# Category Mapping & Unified Interest Analysis

## Problem Statement

Cross-platform analytics faces a fundamental challenge: **each platform uses different taxonomies**.

### Example: The Same User's Interests

| Platform | Category Name | What It Means |
|----------|---------------|---------------|
| Spotify  | "Bollywood"   | Music genre |
| YouTube  | "drama"       | Video content type |
| Amazon   | "home_kitchen" | Product category |

These are **conceptually related** (user interested in Indian culture) but have **different names**, making direct cross-platform interest analysis impossible.

---

## Solution: Category Normalization

We create a **unified taxonomy** that maps platform-specific categories to normalized concepts.

### Architecture

```
Platform Categories          Mapping Table         Unified Categories
─────────────────────       ───────────────        ──────────────────
Spotify: "Bollywood"    →                      →   "indian_entertainment"
YouTube: "drama"        →   category_mapping   →   "indian_entertainment"
YouTube: "bollywood"    →                      →   "indian_entertainment"

Spotify: "Workout"      →                      →   "fitness"
YouTube: "fitness"      →   category_mapping   →   "fitness"
Amazon: "sports"        →                      →   "fitness"
```

---

## Implementation

### Step 1: Create Category Mapping

**File:** `scripts/utilities/build_unified_interest_matrix.py`

This script creates two tables:

#### 1. `category_mapping`
Maps platform-specific categories to unified concepts.

**Schema:**
```sql
platform             STRING   -- spotify, youtube, amazon
original_category    STRING   -- Platform's category name
unified_category     STRING   -- Normalized category name
domain               STRING   -- High-level domain grouping
```

**Example Mappings:**

| Domain | Unified Category | Platform Mappings |
|--------|------------------|-------------------|
| **Entertainment** | indian_entertainment | spotify:Bollywood, spotify:Filmi, youtube:drama, youtube:bollywood_music |
| **Health & Wellness** | fitness | spotify:Workout, youtube:fitness, amazon:sports_outdoors |
| **Gaming & Tech** | gaming | spotify:Gaming Soundtracks, youtube:gaming, youtube:gaming_tutorials |

#### 2. `unified_interest_matrix`
Aggregates user interests using unified categories.

**Schema:**
```sql
user_id                   STRING
unified_category          STRING         -- Normalized category
domain                    STRING         -- Interest domain
platforms                 ARRAY<STRING>  -- Platforms where interest appears
platform_count            INT64          -- Number of platforms
avg_preference_score      FLOAT64        -- Average preference
total_engagement_count    INT64          -- Total engagement
top_original_categories   ARRAY<STRUCT>  -- Original category details
```

**Example Row:**
```
user_id: user_27
unified_category: indian_entertainment
domain: Entertainment
platforms: ["spotify", "youtube"]
platform_count: 2
avg_preference_score: 0.85
total_engagement_count: 120
top_original_categories: [
  {platform: "spotify", original_category: "Bollywood", score: 0.9},
  {platform: "youtube", original_category: "drama", score: 0.8}
]
```

---

## Usage

### Step 1: Build the Unified Interest Matrix

```bash
python scripts/utilities/build_unified_interest_matrix.py
```

**Output:**
```
============================================================
Build Unified Interest Matrix
============================================================
✓ Connected to BigQuery

Creating category mapping table...
✓ Category mapping created

Building unified interest matrix...
✓ Unified interest matrix created

  Total rows: 450
  Unique users: 100
  Unique unified categories: 15
  Multi-platform interests: 180

============================================================
Category Mapping Summary
============================================================

Entertainment:
  indian_entertainment      ← spotify:Bollywood, spotify:Filmi, youtube:drama
  entertainment             ← youtube:comedy
  
Health & Wellness:
  fitness                   ← spotify:Workout, youtube:fitness, amazon:sports_outdoors
  wellness                  ← spotify:Chill, youtube:health, youtube:yoga
  
Gaming & Tech:
  gaming                    ← spotify:Gaming Soundtracks, youtube:gaming
  technology                ← youtube:technology_updates, amazon:electronics
```

### Step 2: Run Analytics with Unified Categories

```bash
python scripts/08_run_analytics.py
```

The analytics script will automatically detect and use the unified interest matrix.

**New Output Section:**
```
================================================================================
📊 Multi-Platform Interests (Unified Categories)
================================================================================
Interests mapped to unified categories across platforms

unified_category      domain           platform_count  platforms              user_count  avg_preference  total_engagement
indian_entertainment  Entertainment    2               spotify, youtube       28          0.82            340
fitness               Health & Wellness 3              amazon, spotify, youtube 15         0.75            180
gaming                Gaming & Tech     2               spotify, youtube       18          0.68            220
```

---

## Benefits

### Before (Without Mapping):
❌ No cross-platform interest overlap detected
❌ "Multi-Platform Interests" shows empty results
❌ Can't identify users with same interests across platforms

### After (With Mapping):
✅ **28 users** interested in "indian_entertainment" across Spotify & YouTube
✅ **15 users** interested in "fitness" across all 3 platforms
✅ **18 users** interested in "gaming" across Spotify & YouTube

---

## Customization

### Adding New Mappings

Edit `scripts/utilities/build_unified_interest_matrix.py` and add to the mapping list:

```python
# Add your custom mappings
STRUCT('spotify', 'Your_Category', 'unified_name', 'Domain'),
STRUCT('youtube', 'Another_Category', 'unified_name', 'Domain'),
```

**Example: Adding Food/Cooking Domain**
```python
STRUCT('spotify', 'Cooking Playlists', 'cooking', 'Food & Cooking'),
STRUCT('youtube', 'cooking', 'cooking', 'Food & Cooking'),
STRUCT('youtube', 'recipes', 'cooking', 'Food & Cooking'),
STRUCT('amazon', 'kitchen_appliances', 'cooking', 'Food & Cooking'),
```

### Creating Domain-Specific Views

```sql
-- View: Fitness enthusiasts across all platforms
CREATE VIEW fitness_users AS
SELECT 
  user_id,
  platforms,
  avg_preference_score,
  total_engagement_count
FROM `project.dataset.unified_interest_matrix`
WHERE unified_category = 'fitness'
  AND platform_count >= 2
ORDER BY avg_preference_score DESC;
```

---

## Advanced Use Cases

### 1. Multi-Platform Campaign Targeting

**Goal:** Find users interested in Indian entertainment across Spotify + YouTube

```sql
SELECT 
  uim.user_id,
  upm.age,
  upm.country,
  uim.avg_preference_score,
  uim.platforms
FROM `project.dataset.unified_interest_matrix` uim
JOIN `project.dataset.user_profile_master` upm USING (user_id)
WHERE uim.unified_category = 'indian_entertainment'
  AND uim.platform_count >= 2
  AND uim.avg_preference_score > 0.7
ORDER BY uim.avg_preference_score DESC;
```

### 2. Cross-Platform Content Strategy

**Goal:** Identify interest domains with high cross-platform presence

```sql
SELECT 
  domain,
  COUNT(DISTINCT user_id) as total_users,
  SUM(CASE WHEN platform_count = 3 THEN 1 ELSE 0 END) as users_on_all_platforms,
  ROUND(AVG(avg_preference_score), 3) as avg_engagement
FROM `project.dataset.unified_interest_matrix`
GROUP BY domain
HAVING total_users >= 10
ORDER BY users_on_all_platforms DESC;
```

### 3. Lookalike Audience Building

**Goal:** Find users similar to high-value customers

```sql
WITH high_value_interests AS (
  SELECT DISTINCT unified_category
  FROM `project.dataset.unified_interest_matrix`
  WHERE user_id IN ('user_27', 'user_42', 'user_65')  -- High-value users
)
SELECT 
  uim.user_id,
  COUNT(DISTINCT uim.unified_category) as matching_interests,
  AVG(uim.avg_preference_score) as avg_affinity
FROM `project.dataset.unified_interest_matrix` uim
WHERE uim.unified_category IN (SELECT unified_category FROM high_value_interests)
  AND uim.user_id NOT IN ('user_27', 'user_42', 'user_65')
GROUP BY uim.user_id
HAVING matching_interests >= 2
ORDER BY matching_interests DESC, avg_affinity DESC
LIMIT 50;
```

---

## Maintenance

### Regular Updates

As your platform data evolves, update mappings periodically:

1. **Discover new categories:**
```sql
-- Find unmapped categories
SELECT 
  platform,
  category,
  COUNT(DISTINCT user_id) as user_count
FROM `project.dataset.category_preferences`
WHERE NOT EXISTS (
  SELECT 1 FROM `project.dataset.category_mapping`
  WHERE platform = category_preferences.platform
    AND original_category = category_preferences.category
)
GROUP BY platform, category
ORDER BY user_count DESC;
```

2. **Update mapping script** with new categories

3. **Rebuild unified matrix:**
```bash
python scripts/utilities/build_unified_interest_matrix.py
```

---

## Alternative Approaches

If manual mapping is too labor-intensive, consider:

### Option 1: Semantic Similarity (ML-based)

Use embeddings to automatically find similar categories:

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

categories = ["Bollywood", "drama", "bollywood_music", "Workout", "fitness"]
embeddings = model.encode(categories)

# Calculate cosine similarity
# Group categories with similarity > threshold
```

### Option 2: Co-occurrence Based Mapping

Automatically group categories that appear together:

```sql
-- Find categories that co-occur frequently across users
SELECT 
  p1.platform as platform1,
  p1.category as category1,
  p2.platform as platform2,
  p2.category as category2,
  COUNT(DISTINCT p1.user_id) as user_overlap
FROM category_preferences p1
JOIN category_preferences p2 
  ON p1.user_id = p2.user_id
  AND p1.platform != p2.platform
GROUP BY 1,2,3,4
HAVING user_overlap >= 10
ORDER BY user_overlap DESC;
```

### Option 3: LLM-Based Semantic Mapping

Use GPT/Claude to automatically categorize:

```python
prompt = f"""
Given these categories from different platforms, group them into unified concepts:
Spotify: {spotify_categories}
YouTube: {youtube_categories}
Amazon: {amazon_categories}

Return mappings in JSON format.
"""
```

---

## Summary

✅ **Problem Solved:** Different taxonomies across platforms
✅ **Solution:** Unified category mapping
✅ **Result:** Meaningful cross-platform interest analysis
✅ **Benefit:** Target users with consistent interests across platforms

**Next Steps:**
1. Run `python scripts/utilities/build_unified_interest_matrix.py`
2. Run `python scripts/08_run_analytics.py`
3. See multi-platform interests in action!

