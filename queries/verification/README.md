# Verification Queries

This folder contains SQL queries used for verifying and inspecting data quality.

## Files

- **verify_normalized_tables.sql** - Comprehensive verification queries for checking the normalized tables (`preference_summary`, `category_preferences`, `user_platform_presence`)

## Usage

These queries are not part of the main data pipeline but are useful for:
- Validating data extraction
- Debugging data issues
- Exploring data quality
- Understanding data distributions

Run these queries using:
1. The utility script: `python scripts/utilities/verify_normalized_tables.py`
2. BigQuery Console (copy-paste individual queries)
3. Any BigQuery client tool

