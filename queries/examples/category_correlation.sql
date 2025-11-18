-- ============================================================================
-- Category Correlation Analysis Query
-- Content-to-commerce mapping insights
-- ============================================================================
-- NOTE: Analytics are now calculated in real-time by scripts/08_run_analytics.py
-- This query shows how to calculate correlations from derived tables
-- ============================================================================

-- Top Category Correlations Across All Platforms
WITH category_users AS (
  SELECT DISTINCT
    user_id,
    platform,
    category
  FROM `your-project-id.preference_analytics.category_preferences`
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
LIMIT 30;

-- ============================================================================
-- Content-to-Commerce Pipeline Analysis
-- Spotify/YouTube interests → Amazon purchases
-- ============================================================================
WITH category_users AS (
  SELECT DISTINCT user_id, platform, category
  FROM `your-project-id.preference_analytics.category_preferences`
  WHERE preference_score > 0.1
)

SELECT
  s.platform as content_platform,
  s.category as content_category,
  a.category as amazon_category,
  COUNT(DISTINCT s.user_id) as users,
  ROUND(COUNT(DISTINCT s.user_id) * 100.0 / 
    (SELECT COUNT(DISTINCT user_id) FROM category_users 
     WHERE platform = s.platform AND category = s.category), 2) as conversion_rate_pct
FROM category_users s
INNER JOIN category_users a
  ON s.user_id = a.user_id
  AND a.platform = 'amazon'
WHERE s.platform IN ('spotify', 'youtube')
GROUP BY s.platform, s.category, a.category
HAVING COUNT(DISTINCT s.user_id) >= 2
ORDER BY users DESC
LIMIT 20;
