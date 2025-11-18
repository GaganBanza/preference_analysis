-- ============================================================================
-- Normalized Table Schemas - Extracted Metrics
-- ============================================================================
--
-- This script creates schemas for normalized tables that store extracted
-- metrics from raw preference documents:
-- - preference_summary (per-user, per-platform metrics)
-- - category_preferences (category-level preferences)
-- - user_platform_presence (platform usage tracking)
--
-- Run this AFTER core schemas are created (01_create_core_schemas.sql)
-- ============================================================================

-- Replace these variables with your actual values:
-- ${GCP_PROJECT_ID} - Your GCP Project ID
-- ${GCP_DATASET_ID} - Dataset name (e.g., preference_analytics)

-- ============================================================================
-- Preference Summary Table
-- Normalized key metrics for quick analysis
-- ============================================================================
CREATE TABLE IF NOT EXISTS `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.preference_summary` (
  user_id STRING NOT NULL,
  platform STRING NOT NULL,
  document_date DATE NOT NULL,
  
  -- Engagement Metrics
  engagement_score FLOAT64,
  diversity_score FLOAT64,
  activity_level STRING,  -- low, moderate, high
  
  -- Platform-Specific Metrics (simplified JSON)
  platform_metrics JSON,  -- Store platform-specific metrics
  
  -- AI-Generated Fields
  personality_traits ARRAY<STRING>,
  primary_interests ARRAY<STRING>,
  
  created_at TIMESTAMP NOT NULL,
  updated_at TIMESTAMP NOT NULL
)
PARTITION BY document_date
CLUSTER BY user_id, platform
OPTIONS(
  description="Normalized preference summary metrics"
);

-- ============================================================================
-- Category Preferences Table
-- Normalized category preferences across platforms
-- ============================================================================
CREATE TABLE IF NOT EXISTS `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.category_preferences` (
  user_id STRING NOT NULL,
  platform STRING NOT NULL,
  category STRING NOT NULL,
  
  -- Preference Metrics
  preference_score FLOAT64,  -- 0-1 normalized
  engagement_count INT64,    -- orders/views/tracks count
  engagement_percentage FLOAT64,
  
  -- Value Metrics (for e-commerce)
  total_spent FLOAT64,
  average_value FLOAT64,
  
  -- Temporal
  document_date DATE NOT NULL,
  
  created_at TIMESTAMP NOT NULL
)
PARTITION BY document_date
CLUSTER BY platform, category
OPTIONS(
  description="Category-level preferences across platforms"
);

-- ============================================================================
-- User Platform Presence Table
-- Track which platforms each user uses
-- ============================================================================
CREATE TABLE IF NOT EXISTS `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.user_platform_presence` (
  user_id STRING NOT NULL,
  platform STRING NOT NULL,
  is_active BOOL,
  last_activity_date DATE,
  engagement_level STRING,
  
  -- Latest metrics
  latest_document_date DATE,
  engagement_score FLOAT64,
  diversity_score FLOAT64,
  
  created_at TIMESTAMP NOT NULL,
  updated_at TIMESTAMP NOT NULL
)
CLUSTER BY user_id, platform
OPTIONS(
  description="User presence across platforms"
);

-- ============================================================================
-- Verification
-- ============================================================================
-- SELECT table_name FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.__TABLES__`
-- WHERE table_name IN ('preference_summary', 'category_preferences', 'user_platform_presence');

