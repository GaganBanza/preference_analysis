-- ============================================================
-- Verification Queries for Derived Tables
-- Run after executing 07_build_derived_tables.py
-- ============================================================

-- 1. Check row counts for all derived tables
-- ============================================================
SELECT 'user_interest_matrix' as table_name, COUNT(*) as row_count
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.user_interest_matrix`
UNION ALL
SELECT 'user_profile_master' as table_name, COUNT(*) as row_count
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.user_profile_master`
UNION ALL
SELECT 'platform_audience_summary' as table_name, COUNT(*) as row_count
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.platform_audience_summary`
ORDER BY table_name;

-- 2. User Interest Matrix - Overview
-- ============================================================
SELECT 
  COUNT(DISTINCT user_id) as unique_users,
  COUNT(DISTINCT interest) as unique_interests,
  COUNT(*) as total_user_interest_pairs,
  ROUND(AVG(overall_interest_score), 3) as avg_interest_score,
  ROUND(AVG(total_engagement_count), 2) as avg_engagement_count,
  ROUND(AVG(ARRAY_LENGTH(platforms)), 2) as avg_platforms_per_interest
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.user_interest_matrix`;

-- 3. User Interest Matrix - Sample Records
-- ============================================================
SELECT 
  user_id,
  interest,
  platforms,
  ROUND(overall_interest_score, 3) as interest_score,
  total_engagement_count,
  last_document_date
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.user_interest_matrix`
ORDER BY overall_interest_score DESC
LIMIT 20;

-- 4. Top Interests Across All Users
-- ============================================================
SELECT 
  interest,
  COUNT(DISTINCT user_id) as user_count,
  ROUND(AVG(overall_interest_score), 3) as avg_score,
  SUM(total_engagement_count) as total_engagement,
  ARRAY_AGG(DISTINCT platform IGNORE NULLS) as platforms_with_interest
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.user_interest_matrix`,
UNNEST(platforms) as platform
GROUP BY interest
ORDER BY user_count DESC, avg_score DESC
LIMIT 30;

-- 5. Cross-Platform Interests (Interests present on multiple platforms)
-- ============================================================
SELECT 
  interest,
  COUNT(DISTINCT user_id) as user_count,
  ARRAY_LENGTH(ARRAY_AGG(DISTINCT platform IGNORE NULLS)) as platform_count,
  ARRAY_AGG(DISTINCT platform IGNORE NULLS ORDER BY platform) as platforms,
  ROUND(AVG(overall_interest_score), 3) as avg_score
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.user_interest_matrix`,
UNNEST(platforms) as platform
GROUP BY interest
HAVING ARRAY_LENGTH(ARRAY_AGG(DISTINCT platform IGNORE NULLS)) >= 2
ORDER BY user_count DESC
LIMIT 20;

-- 6. User Profile Master - Overview
-- ============================================================
SELECT 
  COUNT(DISTINCT user_id) as total_users,
  COUNT(DISTINCT country) as unique_countries,
  COUNT(DISTINCT city) as unique_cities,
  ROUND(AVG(age), 1) as avg_age,
  ROUND(AVG(avg_engagement_score), 3) as avg_engagement,
  ROUND(AVG(avg_diversity_score), 2) as avg_diversity,
  ROUND(AVG(ARRAY_LENGTH(platforms)), 2) as avg_platforms_per_user,
  ROUND(AVG(ARRAY_LENGTH(interests)), 2) as avg_interests_per_user
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.user_profile_master`;

-- 7. User Profile Master - Sample Records
-- ============================================================
SELECT 
  user_id,
  age,
  city,
  country,
  gender,
  income_bucket,
  platforms,
  ROUND(avg_engagement_score, 3) as engagement,
  ROUND(avg_diversity_score, 2) as diversity,
  ARRAY_LENGTH(personality_traits) as num_traits,
  ARRAY_LENGTH(interests) as num_interests
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.user_profile_master`
ORDER BY avg_engagement_score DESC
LIMIT 15;

-- 8. User Profile Demographics Breakdown
-- ============================================================
SELECT 
  country,
  COUNT(*) as user_count,
  ROUND(AVG(age), 1) as avg_age,
  ROUND(AVG(avg_engagement_score), 3) as avg_engagement,
  ROUND(AVG(ARRAY_LENGTH(platforms)), 2) as avg_platforms
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.user_profile_master`
GROUP BY country
ORDER BY user_count DESC;

-- 9. Multi-Platform Users
-- ============================================================
SELECT 
  ARRAY_LENGTH(platforms) as platform_count,
  COUNT(*) as user_count,
  ROUND(AVG(avg_engagement_score), 3) as avg_engagement,
  ROUND(AVG(avg_diversity_score), 2) as avg_diversity,
  ROUND(AVG(ARRAY_LENGTH(interests)), 2) as avg_interests
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.user_profile_master`
GROUP BY platform_count
ORDER BY platform_count DESC;

-- 10. Platform Audience Summary - All Records
-- ============================================================
SELECT 
  platform,
  user_count,
  ROUND(avg_engagement_score, 3) as avg_engagement,
  ROUND(avg_diversity_score, 2) as avg_diversity,
  calculated_at
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.platform_audience_summary`
ORDER BY user_count DESC;

-- 11. Platform Engagement Comparison
-- ============================================================
WITH platform_metrics AS (
  SELECT
    platform,
    user_count,
    avg_engagement_score,
    avg_diversity_score
  FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.platform_audience_summary`
)
SELECT
  platform,
  user_count,
  ROUND(avg_engagement_score, 3) as engagement,
  ROUND(avg_diversity_score, 2) as diversity,
  ROUND(user_count * 100.0 / SUM(user_count) OVER(), 2) as user_percentage,
  ROUND((avg_engagement_score - AVG(avg_engagement_score) OVER()) * 100, 2) as engagement_vs_avg_pct
FROM platform_metrics
ORDER BY user_count DESC;

-- 12. Top Users by Interest Diversity
-- ============================================================
SELECT 
  user_id,
  COUNT(DISTINCT interest) as interest_count,
  ARRAY_AGG(interest ORDER BY overall_interest_score DESC LIMIT 5) as top_interests,
  ROUND(AVG(overall_interest_score), 3) as avg_score,
  SUM(total_engagement_count) as total_engagement
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.user_interest_matrix`
GROUP BY user_id
ORDER BY interest_count DESC
LIMIT 20;

-- 13. Users with All 3 Platforms
-- ============================================================
SELECT 
  user_id,
  age,
  country,
  platforms,
  ROUND(avg_engagement_score, 3) as engagement,
  ARRAY_LENGTH(interests) as interest_count,
  interests
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.user_profile_master`
WHERE ARRAY_LENGTH(platforms) = 3
ORDER BY avg_engagement_score DESC
LIMIT 10;

-- 14. Data Quality Checks
-- ============================================================
SELECT 
  'user_interest_matrix' as table_name,
  COUNT(*) as total_rows,
  SUM(CASE WHEN user_id IS NULL THEN 1 ELSE 0 END) as null_user_id,
  SUM(CASE WHEN interest IS NULL THEN 1 ELSE 0 END) as null_interest,
  SUM(CASE WHEN overall_interest_score IS NULL THEN 1 ELSE 0 END) as null_score,
  SUM(CASE WHEN platforms IS NULL OR ARRAY_LENGTH(platforms) = 0 THEN 1 ELSE 0 END) as empty_platforms
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.user_interest_matrix`
UNION ALL
SELECT 
  'user_profile_master' as table_name,
  COUNT(*) as total_rows,
  SUM(CASE WHEN user_id IS NULL THEN 1 ELSE 0 END) as null_user_id,
  0 as null_interest,
  SUM(CASE WHEN avg_engagement_score IS NULL THEN 1 ELSE 0 END) as null_score,
  SUM(CASE WHEN platforms IS NULL OR ARRAY_LENGTH(platforms) = 0 THEN 1 ELSE 0 END) as empty_platforms
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.user_profile_master`;

-- 15. Interest Coverage by Platform
-- ============================================================
SELECT 
  platform,
  COUNT(DISTINCT interest) as unique_interests,
  COUNT(DISTINCT user_id) as unique_users,
  COUNT(*) as total_user_interest_pairs,
  ROUND(AVG(overall_interest_score), 3) as avg_interest_score
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.user_interest_matrix`,
UNNEST(platforms) as platform
GROUP BY platform
ORDER BY unique_interests DESC;

