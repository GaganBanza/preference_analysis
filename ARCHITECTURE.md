# Cross-Platform Preference Analytics - Architecture

## Overview

This system analyzes user preferences across Spotify, YouTube, and Amazon to generate cross-platform insights for marketing and content strategy.

## Data Flow Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                         DATA PREPARATION                             │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  01. Generate Synthetic Data  →  synthetic_data/*.json              │
│  02. Copy to Data Directory   →  data/*.json                        │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
                                   ↓
┌─────────────────────────────────────────────────────────────────────┐
│                      BIGQUERY SCHEMA SETUP                           │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  03. Create Schema            →  Creates BigQuery tables             │
│      - Core tables (raw documents, users)                           │
│      - Normalized tables (summaries, categories, presence)          │
│      - Analytics schemas (intentionally empty)                      │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
                                   ↓
┌─────────────────────────────────────────────────────────────────────┐
│                       DATA INGESTION LAYER                           │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  04. Load Preference Documents → preference_documents (raw JSON)     │
│  05. Load User Table           → users (demographics)                │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
                                   ↓
┌─────────────────────────────────────────────────────────────────────┐
│                     NORMALIZED DATA LAYER                            │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  06. Extract Normalized Tables → 3 normalized tables:                │
│      ├─ preference_summary        (per-user-per-platform metrics)   │
│      ├─ category_preferences      (user interests by category)      │
│      └─ user_platform_presence    (platform activity status)        │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
                                   ↓
┌─────────────────────────────────────────────────────────────────────┐
│                      DERIVED TABLES LAYER                            │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  07. Build Derived Tables      → 3 derived tables:                   │
│      ├─ user_interest_matrix      (aggregated interests)            │
│      ├─ user_profile_master       (unified user profiles)           │
│      └─ platform_audience_summary (platform-level aggregates)       │
│                                                                      │
│  Note: These tables are DROP and CREATE fresh each run              │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
                                   ↓
┌─────────────────────────────────────────────────────────────────────┐
│                    ANALYTICS LAYER (Real-Time)                       │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  08. Run Analytics             → Displays insights (NO table writes):│
│      ├─ Cross-platform coherence  (user preference alignment)       │
│      ├─ Platform synergy          (media mix optimization)          │
│      ├─ Category correlation      (content-to-commerce)             │
│      └─ Interest overlap          (shared interests)                │
│                                                                      │
│  Note: Analytics are calculated fresh each run, not stored          │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

## Table Schema Hierarchy

### Core Tables (Raw Data)
```
preference_documents     - Raw JSON documents from each platform
users                   - User demographics
```

### Normalized Tables (Extracted & Cleaned)
```
preference_summary       - Per-user-per-platform metrics
category_preferences     - User interests by category
user_platform_presence  - Platform activity status
```

### Derived Tables (Aggregated Features)
```
user_interest_matrix      - Cross-platform interest aggregation
user_profile_master       - Unified user profiles with demographics
platform_audience_summary - Platform-level audience metrics
```

### Analytics (Real-Time, No Storage)
```
✗ cross_platform_coherence   - NOT STORED (calculated in script 08)
✗ platform_synergy_analysis  - NOT STORED (calculated in script 08)
✗ category_correlation       - NOT STORED (calculated in script 08)
```

## Key Architectural Decisions

### ✅ Why Derived Tables are Rebuilt (DROP + CREATE)

**Rationale:**
- Derived tables are pure aggregations of normalized data
- Fresh rebuild ensures no stale data or schema conflicts
- Simpler than managing incremental updates
- Typical for batch ETL pipelines

**Trade-offs:**
- ✅ Always fresh and consistent
- ✅ No historical accumulation
- ✅ Avoids partitioning/clustering conflicts
- ❌ Slightly slower (but acceptable for demo/prototype)

### ✅ Why Analytics Results are NOT Stored

**Rationale (Option A - Real-Time Analytics):**
- This is a demo/prototype with synthetic data
- Analytics should be calculated fresh each time
- No need for historical trend tracking
- Clean separation between data prep and analysis

**Benefits:**
- ✅ No duplicate synthetic data accumulation
- ✅ Always reflect latest derived tables
- ✅ Easier to iterate on analytics logic
- ✅ Cleaner architecture for demos

**Alternative (for Production):**
If you need historical analytics tracking, you can:
1. Uncomment analytics schemas in `queries/04_create_analytics_schemas.sql`
2. Modify script 08 to INSERT instead of just display
3. Add partitioning by `calculation_date` for time-series analysis

## Verification & Utilities

```
scripts/utilities/
├── verify_normalized_tables.py  - Verify normalized table data
└── verify_derived_tables.py     - Verify derived table data

queries/verification/
├── verify_normalized_tables.sql - Verification queries for normalized tables
└── verify_derived_tables.sql    - Verification queries for derived tables
```

These are separate from the main pipeline and used for data quality checks.

## Example Queries

```
queries/examples/
├── example_analytics.sql       - 10 ready-to-run analysis queries
├── platform_synergy.sql        - Media mix optimization queries
├── category_correlation.sql    - Content-to-commerce mapping
└── cross_platform_summary.sql  - High-level overview queries
```

These queries calculate analytics in real-time from derived tables. They're templates you can copy/modify for custom analysis.

## Workflow Summary

### Full Pipeline Run
```bash
# 1. Data Preparation (optional - use existing data)
python scripts/01_generate_synthetic_data.py
python scripts/02_copy_synthetic_to_data.py

# 2. Schema Setup
python scripts/03_create_schema.py

# 3. Data Ingestion
python scripts/04_load_preference_documents.py
python scripts/05_load_user_table.py

# 4. Data Transformation
python scripts/06_extract_normalized_tables.py
python scripts/07_build_derived_tables.py

# 5. Analytics Report
python scripts/08_run_analytics.py

# 6. Verification (optional)
python scripts/utilities/verify_normalized_tables.py
python scripts/utilities/verify_derived_tables.py
```

### Incremental Updates
If you modify source data:
```bash
# Re-run from step 4
python scripts/04_load_preference_documents.py
python scripts/05_load_user_table.py
python scripts/06_extract_normalized_tables.py
python scripts/07_build_derived_tables.py
python scripts/08_run_analytics.py
```

If you only need to recalculate analytics:
```bash
# Just re-run analytics (reads from derived tables)
python scripts/08_run_analytics.py
```

## Design Principles

1. **Separation of Concerns**
   - Data ingestion → Normalization → Derived features → Analytics
   - Each layer has a clear purpose

2. **Idempotency**
   - Scripts can be re-run safely
   - Tables use DROP/CREATE or INSERT patterns appropriately

3. **Data Quality**
   - Verification scripts for each major layer
   - Clear data lineage

4. **Flexibility**
   - Analytics calculated fresh (easy to modify logic)
   - Example queries as templates for custom analysis
   - Can switch to stored analytics if needed

5. **Demo-Optimized**
   - Fast iteration on analytics
   - No accumulation of test/synthetic data
   - Clear, readable output

## Future Enhancements (Production)

If moving to production, consider:

1. **Incremental Updates**
   - Change derived tables to MERGE instead of DROP/CREATE
   - Add change data capture (CDC)

2. **Historical Analytics**
   - Enable analytics table storage with partitioning
   - Track metrics over time

3. **Scheduling**
   - Add Airflow/Cloud Composer DAGs
   - Schedule periodic runs

4. **Data Validation**
   - Add great_expectations or dbt tests
   - Automated data quality checks

5. **Monitoring**
   - Add logging and alerting
   - Track pipeline performance metrics

