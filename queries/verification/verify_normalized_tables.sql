-- ============================================================
-- Verification Queries for Normalized Tables
-- Run after executing 06_extract_normalized_tables.py
-- ============================================================

-- 1. Check row counts for all normalized tables
-- ============================================================
SELECT 'preference_summary' as table_name, COUNT(*) as row_count
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.preference_summary`
UNION ALL
SELECT 'category_preferences' as table_name, COUNT(*) as row_count
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.category_preferences`
UNION ALL
SELECT 'user_platform_presence' as table_name, COUNT(*) as row_count
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.user_platform_presence`
ORDER BY table_name;

-- 2. Check preference_summary data by platform
-- ============================================================
SELECT 
  platform,
  COUNT(*) as total_records,
  COUNT(DISTINCT user_id) as unique_users,
  ROUND(AVG(engagement_score), 3) as avg_engagement,
  ROUND(AVG(diversity_score), 2) as avg_diversity,
  COUNT(DISTINCT activity_level) as distinct_activity_levels
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.preference_summary`
GROUP BY platform
ORDER BY platform;

-- 3. Sample preference_summary records
-- ============================================================
SELECT 
  user_id,
  platform,
  document_date,
  ROUND(engagement_score, 3) as engagement,
  ROUND(diversity_score, 2) as diversity,
  activity_level,
  ARRAY_LENGTH(personality_traits) as num_traits,
  ARRAY_LENGTH(primary_interests) as num_interests
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.preference_summary`
ORDER BY document_date DESC, platform
LIMIT 10;

-- 4. Check category_preferences distribution by platform
-- ============================================================
SELECT 
  platform,
  COUNT(*) as total_categories,
  COUNT(DISTINCT category) as unique_categories,
  COUNT(DISTINCT user_id) as unique_users,
  ROUND(AVG(preference_score), 3) as avg_preference_score,
  ROUND(AVG(engagement_percentage), 2) as avg_engagement_pct
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.category_preferences`
GROUP BY platform
ORDER BY platform;

-- 5. Top categories by platform
-- ============================================================
SELECT 
  platform,
  category,
  COUNT(DISTINCT user_id) as users_interested,
  ROUND(AVG(preference_score), 3) as avg_score,
  ROUND(AVG(engagement_percentage), 2) as avg_engagement_pct
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.category_preferences`
GROUP BY platform, category
HAVING COUNT(DISTINCT user_id) >= 2
ORDER BY platform, users_interested DESC, avg_score DESC
LIMIT 20;

-- 6. Check user_platform_presence data
-- ============================================================
SELECT 
  platform,
  COUNT(*) as total_records,
  COUNT(DISTINCT user_id) as unique_users,
  SUM(CASE WHEN is_active THEN 1 ELSE 0 END) as active_users,
  ROUND(AVG(engagement_score), 3) as avg_engagement,
  ROUND(AVG(diversity_score), 2) as avg_diversity
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.user_platform_presence`
GROUP BY platform
ORDER BY platform;

-- 7. Sample user_platform_presence records
-- ============================================================
SELECT 
  user_id,
  platform,
  is_active,
  last_activity_date,
  engagement_level,
  ROUND(engagement_score, 3) as engagement,
  ROUND(diversity_score, 2) as diversity
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.user_platform_presence`
ORDER BY last_activity_date DESC
LIMIT 10;

-- 8. Cross-platform user coverage
-- ============================================================
SELECT 
  user_id,
  COUNT(DISTINCT platform) as num_platforms,
  STRING_AGG(platform, ', ' ORDER BY platform) as platforms
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.user_platform_presence`
GROUP BY user_id
ORDER BY num_platforms DESC, user_id
LIMIT 20;

-- 9. Check for users with all 3 platforms
-- ============================================================
SELECT 
  COUNT(*) as users_with_all_platforms
FROM (
  SELECT user_id
  FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.user_platform_presence`
  GROUP BY user_id
  HAVING COUNT(DISTINCT platform) = 3
);

-- 10. Activity level distribution
-- ============================================================
SELECT 
  platform,
  activity_level,
  COUNT(*) as count
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.preference_summary`
GROUP BY platform, activity_level
ORDER BY platform, activity_level;

-- 11. Engagement and diversity score ranges
-- ============================================================
SELECT 
  platform,
  MIN(engagement_score) as min_engagement,
  MAX(engagement_score) as max_engagement,
  ROUND(AVG(engagement_score), 3) as avg_engagement,
  MIN(diversity_score) as min_diversity,
  MAX(diversity_score) as max_diversity,
  ROUND(AVG(diversity_score), 2) as avg_diversity
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.preference_summary`
GROUP BY platform
ORDER BY platform;

-- 12. Sample user complete profile (all 3 normalized tables)
-- ============================================================
WITH sample_user AS (
  SELECT user_id
  FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.user_platform_presence`
  GROUP BY user_id
  HAVING COUNT(DISTINCT platform) = 3
  LIMIT 1
)
SELECT 
  'preference_summary' as source_table,
  ps.user_id,
  ps.platform,
  ps.engagement_score,
  ps.diversity_score,
  ps.activity_level,
  ARRAY_TO_STRING(ps.primary_interests, ', ') as interests,
  NULL as category,
  NULL as preference_score
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.preference_summary` ps
WHERE ps.user_id = (SELECT user_id FROM sample_user)
UNION ALL
SELECT 
  'category_preferences' as source_table,
  cp.user_id,
  cp.platform,
  NULL as engagement_score,
  NULL as diversity_score,
  NULL as activity_level,
  NULL as interests,
  cp.category,
  cp.preference_score
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.category_preferences` cp
WHERE cp.user_id = (SELECT user_id FROM sample_user)
ORDER BY source_table, platform, preference_score DESC;

-- 13. Data quality checks
-- ============================================================
-- Check for NULL values in key fields
SELECT 
  'preference_summary' as table_name,
  COUNT(*) as total_rows,
  SUM(CASE WHEN engagement_score IS NULL THEN 1 ELSE 0 END) as null_engagement,
  SUM(CASE WHEN diversity_score IS NULL THEN 1 ELSE 0 END) as null_diversity,
  SUM(CASE WHEN activity_level IS NULL THEN 1 ELSE 0 END) as null_activity
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.preference_summary`;

-- 14. Category preferences per user by platform
-- ============================================================
SELECT 
  user_id,
  platform,
  COUNT(*) as num_categories,
  ROUND(AVG(preference_score), 3) as avg_score,
  STRING_AGG(category, ', ' ORDER BY preference_score DESC LIMIT 5) as top_5_categories
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.category_preferences`
GROUP BY user_id, platform
ORDER BY user_id, platform;

-- 15. Most popular interests across all users
-- ============================================================
SELECT 
  platform,
  interest,
  COUNT(*) as user_count
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.preference_summary`,
UNNEST(primary_interests) as interest
GROUP BY platform, interest
ORDER BY user_count DESC, platform
LIMIT 30;

