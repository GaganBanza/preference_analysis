-- ============================================================================
-- Cross-Platform Summary Query
-- High-level overview of cross-platform presence
-- ============================================================================
-- NOTE: Analytics are now calculated in real-time by scripts/08_run_analytics.py
-- This query shows how to calculate summary metrics from derived tables
-- ============================================================================

-- Platform Distribution Summary
SELECT
  ARRAY_LENGTH(platforms) as platform_count,
  COUNT(*) as user_count,
  ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 2) as percentage,
  ROUND(AVG(avg_engagement_score), 3) as avg_engagement,
  ROUND(AVG(avg_diversity_score), 2) as avg_diversity,
  ROUND(AVG(ARRAY_LENGTH(interests)), 2) as avg_interests
FROM `your-project-id.preference_analytics.user_profile_master`
GROUP BY platform_count
ORDER BY platform_count DESC;

-- ============================================================================
-- Multi-Platform User Coherence
-- ============================================================================
WITH user_platforms AS (
  SELECT DISTINCT
    user_id,
    platform,
    engagement_score,
    diversity_score
  FROM `your-project-id.preference_analytics.preference_summary`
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
LIMIT 20;

-- ============================================================================
-- Platform Reach & Engagement Overview
-- ============================================================================
SELECT
  platform,
  COUNT(DISTINCT user_id) as total_users,
  ROUND(AVG(engagement_score), 3) as avg_engagement,
  ROUND(AVG(diversity_score), 2) as avg_diversity,
  COUNT(CASE WHEN engagement_level = 'high' THEN 1 END) as high_engagement_users,
  ROUND(COUNT(CASE WHEN engagement_level = 'high' THEN 1 END) * 100.0 / 
    COUNT(*), 2) as high_engagement_pct
FROM `your-project-id.preference_analytics.user_platform_presence`
WHERE is_active = TRUE
GROUP BY platform
ORDER BY total_users DESC;

-- ============================================================================
-- Cross-Platform Interest Overlap
-- ============================================================================
SELECT 
  interest,
  ARRAY_LENGTH(platforms) as platform_count,
  ARRAY_TO_STRING(platforms, ', ') as platforms,
  COUNT(DISTINCT user_id) as user_count,
  ROUND(AVG(overall_interest_score), 3) as avg_interest_score
FROM `your-project-id.preference_analytics.user_interest_matrix`
GROUP BY interest, platforms
HAVING ARRAY_LENGTH(platforms) >= 2  -- Multi-platform interests
ORDER BY user_count DESC
LIMIT 20;
