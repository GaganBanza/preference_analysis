-- ============================================================================
-- Core Schema Creation - Raw & Master Data Tables
-- ============================================================================
--
-- This script creates ONLY the foundational tables that receive data directly:
-- - preference_documents (raw JSON storage)
-- - users (demographics master data)
--
-- Run this FIRST before loading any data.
-- ============================================================================

-- Replace these variables with your actual values:
-- ${GCP_PROJECT_ID} - Your GCP Project ID
-- ${GCP_DATASET_ID} - Dataset name (e.g., preference_analytics)

-- ============================================================================
-- STEP 1: Create Dataset (if it doesn't exist)
-- ============================================================================
CREATE SCHEMA IF NOT EXISTS `${GCP_PROJECT_ID}.${GCP_DATASET_ID}`
OPTIONS(
  description="Cross-platform preference analytics dataset",
  location="US"  -- Change to your preferred location
);

-- ============================================================================
-- STEP 2: Raw Preference Documents Table
-- Stores complete JSON documents for audit and raw access
-- ============================================================================
CREATE TABLE IF NOT EXISTS `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.preference_documents` (
  document_id STRING NOT NULL OPTIONS(description="Unique document identifier"),
  user_id STRING NOT NULL OPTIONS(description="User identifier"),
  platform STRING NOT NULL OPTIONS(description="Platform: spotify, youtube, amazon"),
  document_date DATE NOT NULL OPTIONS(description="Date of preference document"),
  raw_json JSON OPTIONS(description="Complete preference JSON document"),
  created_at TIMESTAMP NOT NULL OPTIONS(description="Document creation timestamp"),
  updated_at TIMESTAMP NOT NULL OPTIONS(description="Last update timestamp"),
  data_quality STRING OPTIONS(description="Data quality: high, medium, low")
)
PARTITION BY document_date
CLUSTER BY user_id, platform
OPTIONS(
  description="Raw preference documents from all platforms"
);

-- ============================================================================
-- STEP 3: Users Table
-- Basic user demographics for analytics
-- ============================================================================
CREATE TABLE IF NOT EXISTS `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.users` (
  user_id STRING NOT NULL,
  age INT64,
  city STRING,
  country STRING,
  gender STRING,
  income_bucket STRING,
  created_at TIMESTAMP NOT NULL,
  updated_at TIMESTAMP NOT NULL
)
CLUSTER BY user_id
OPTIONS(
  description="Basic user demographics (synthetic or real) for cross-platform analytics"
);

-- ============================================================================
-- Verification
-- ============================================================================
-- SELECT table_name FROM `${GCP_PROJECT_ID}.${GCP_DATASET_ID}.__TABLES__`
-- WHERE table_name IN ('preference_documents', 'users');

