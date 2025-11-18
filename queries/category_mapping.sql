-- ============================================================================
-- Category Normalization Mapping
-- Maps platform-specific categories to unified interest domains
-- ============================================================================

-- Create a mapping table for category normalization
CREATE OR REPLACE TABLE `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.category_mapping` AS
SELECT * FROM UNNEST([
  -- Music & Entertainment Domain
  STRUCT('spotify' AS platform, 'Bollywood' AS original_category, 'indian_entertainment' AS unified_category, 'Entertainment' AS domain),
  STRUCT('spotify', 'Filmi', 'indian_entertainment', 'Entertainment'),
  STRUCT('spotify', 'Hindi Pop', 'indian_entertainment', 'Entertainment'),
  STRUCT('spotify', 'Desi Pop', 'indian_entertainment', 'Entertainment'),
  STRUCT('youtube', 'drama', 'indian_entertainment', 'Entertainment'),
  STRUCT('youtube', 'bollywood_music', 'indian_entertainment', 'Entertainment'),
  STRUCT('youtube', 'indian_entertainment', 'indian_entertainment', 'Entertainment'),
  
  STRUCT('spotify', 'Pop', 'pop_music', 'Music'),
  STRUCT('spotify', 'Hip Hop', 'urban_music', 'Music'),
  STRUCT('spotify', 'EDM', 'electronic_music', 'Music'),
  STRUCT('youtube', 'music', 'general_music', 'Music'),
  
  -- Fitness & Wellness Domain
  STRUCT('spotify', 'Workout', 'fitness', 'Health & Wellness'),
  STRUCT('spotify', 'Chill', 'wellness', 'Health & Wellness'),
  STRUCT('youtube', 'fitness', 'fitness', 'Health & Wellness'),
  STRUCT('youtube', 'health', 'wellness', 'Health & Wellness'),
  STRUCT('youtube', 'yoga', 'wellness', 'Health & Wellness'),
  STRUCT('youtube', 'cooking', 'lifestyle', 'Health & Wellness'),
  STRUCT('amazon', 'sports_outdoors', 'fitness', 'Health & Wellness'),
  STRUCT('amazon', 'health_personal_care', 'wellness', 'Health & Wellness'),
  
  -- Gaming & Tech Domain
  STRUCT('spotify', 'Gaming Soundtracks', 'gaming', 'Gaming & Tech'),
  STRUCT('youtube', 'gaming', 'gaming', 'Gaming & Tech'),
  STRUCT('youtube', 'gaming_tutorials', 'gaming', 'Gaming & Tech'),
  STRUCT('youtube', 'technology_updates', 'technology', 'Gaming & Tech'),
  STRUCT('amazon', 'electronics', 'technology', 'Gaming & Tech'),
  STRUCT('amazon', 'video_games', 'gaming', 'Gaming & Tech'),
  
  -- Lifestyle & Culture Domain
  STRUCT('youtube', 'travel', 'lifestyle', 'Lifestyle'),
  STRUCT('youtube', 'comedy', 'entertainment_content', 'Lifestyle'),
  STRUCT('amazon', 'books', 'reading', 'Lifestyle'),
  STRUCT('amazon', 'fashion', 'fashion', 'Lifestyle'),
  STRUCT('amazon', 'beauty', 'beauty', 'Lifestyle'),
  STRUCT('amazon', 'home_kitchen', 'home_lifestyle', 'Lifestyle')
]);

-- Example query: Show mapping
SELECT 
  domain,
  unified_category,
  STRING_AGG(CONCAT(platform, ':', original_category), ', ' ORDER BY platform) as platform_categories
FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.category_mapping`
GROUP BY domain, unified_category
ORDER BY domain, unified_category;

