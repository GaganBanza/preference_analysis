-- ============================================================================
-- Platform Synergy Analysis Query
-- Media mix optimization insights
-- ============================================================================
-- NOTE: Analytics are now calculated in real-time by scripts/08_run_analytics.py
-- This query shows how to calculate synergy metrics from derived tables
-- ============================================================================

-- Platform Reach Summary
WITH platform_reach AS (
  SELECT
    platform,
    COUNT(DISTINCT user_id) as user_count,
    ROUND(AVG(engagement_score), 3) as avg_engagement,
    ROUND(AVG(diversity_score), 2) as avg_diversity
  FROM `your-project-id.preference_analytics.user_platform_presence`
  WHERE is_active = TRUE
  GROUP BY platform
),

-- Platform Overlap Analysis
platform_overlap AS (
  SELECT
    p1.platform as platform1,
    p2.platform as platform2,
    COUNT(DISTINCT p1.user_id) as overlap_users,
    ROUND(COUNT(DISTINCT p1.user_id) * 100.0 / 
      (SELECT COUNT(DISTINCT user_id) 
       FROM `your-project-id.preference_analytics.user_platform_presence`
       WHERE platform = p1.platform), 2) as pct_of_platform1,
    ROUND(COUNT(DISTINCT p1.user_id) * 100.0 / 
      (SELECT COUNT(DISTINCT user_id) 
       FROM `your-project-id.preference_analytics.user_platform_presence`
       WHERE platform = p2.platform), 2) as pct_of_platform2
  FROM `your-project-id.preference_analytics.user_platform_presence` p1
  INNER JOIN `your-project-id.preference_analytics.user_platform_presence` p2
    ON p1.user_id = p2.user_id
    AND p1.platform < p2.platform
  WHERE p1.is_active = TRUE AND p2.is_active = TRUE
  GROUP BY p1.platform, p2.platform
)

-- Final Results
SELECT
  'all_users' as segment_name,
  CURRENT_DATE() as analysis_date,
  
  -- Platform Reach
  MAX(CASE WHEN platform = 'spotify' THEN user_count END) as spotify_reach,
  MAX(CASE WHEN platform = 'youtube' THEN user_count END) as youtube_reach,
  MAX(CASE WHEN platform = 'amazon' THEN user_count END) as amazon_reach,
  
  -- Synergy Scores (overlap percentages)
  MAX(CASE WHEN platform1 = 'spotify' AND platform2 = 'youtube' 
      THEN pct_of_platform1 END) as spotify_youtube_synergy_pct,
  MAX(CASE WHEN platform1 = 'spotify' AND platform2 = 'amazon' 
      THEN pct_of_platform1 END) as spotify_amazon_synergy_pct,
  MAX(CASE WHEN platform1 = 'youtube' AND platform2 = 'amazon' 
      THEN pct_of_platform1 END) as youtube_amazon_synergy_pct,
  
  -- Recommended Budget Allocation (based on reach)
  ROUND(MAX(CASE WHEN platform = 'spotify' THEN user_count END) * 100.0 / 
    SUM(user_count), 1) as recommended_spotify_pct,
  ROUND(MAX(CASE WHEN platform = 'youtube' THEN user_count END) * 100.0 / 
    SUM(user_count), 1) as recommended_youtube_pct,
  ROUND(MAX(CASE WHEN platform = 'amazon' THEN user_count END) * 100.0 / 
    SUM(user_count), 1) as recommended_amazon_pct

FROM platform_reach
CROSS JOIN platform_overlap;

-- ============================================================================
-- Platform Overlap Detail
-- ============================================================================
SELECT
  platform1,
  platform2,
  overlap_users,
  pct_of_platform1 as overlap_pct_of_platform1,
  pct_of_platform2 as overlap_pct_of_platform2
FROM platform_overlap
ORDER BY overlap_users DESC;
