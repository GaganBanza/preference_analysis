# Implementation Guide

## Overview

This guide walks you through complete implementation from zero to working analytics.

---

## Phase 1: Generate Test Data (Optional - 2 minutes)

### 1.1 Generate Synthetic Preferences
```bash
python scripts/01_generate_synthetic_data.py
```
**What it does:** Creates 100 synthetic users with realistic cross-platform correlations  
**Output:** 300 JSON files (100 users × 3 platforms) in `data/synthetic/`

### 1.2 Copy to Data Directory
```bash
python scripts/02_copy_synthetic_to_data.py
```
**What it does:** Copies synthetic files to `data/` for loading  
**Output:** Files ready in `data/` directory

---

## Phase 2: Create All Schemas (1 minute)

### 2.1 Configure GCP
Edit `config.py`:
```python
GCP_PROJECT_ID = 'banza-e0219'
GCP_DATASET_ID = 'preference_analytics'
GCP_SERVICE_ACCOUNT_KEY = 'service-account-key.json'
```

### 2.2 Create BigQuery Schemas
```bash
python scripts/03_create_schema.py
```
**What it does:** Creates ALL table schemas (no data yet)

**Tables Created:**
- **Raw:** `preference_documents`
- **Master:** `users`
- **Normalized:** `preference_summary`, `category_preferences`, `user_platform_presence`
- **Derived:** `user_interest_matrix`, `user_profile_master`, `platform_audience_summary`
- **Analytics:** `cross_platform_coherence`, `platform_synergy_analysis`, `category_correlation`

---

## Phase 3: Load Raw & User Data (2 minutes)

### 3.1 Load Preference Documents
```bash
python scripts/04_load_preference_documents.py
```
**What it does:** Loads JSON files into `preference_documents` table  
**Result:** Raw data stored in BigQuery

### 3.2 Load User Demographics
```bash
python scripts/05_load_user_table.py
```
**What it does:** 
- Reads distinct user_ids from `preference_documents`
- Generates synthetic age, city, country, gender, income
- Populates `users` table

**Result:** User demographics table populated

---

## Phase 4: Build Normalized & Derived Tables (3 minutes)

### 4.1 Extract Normalized Tables
```bash
python scripts/06_extract_normalized_tables.py
```
**What it does:** Extracts metrics and categories from raw JSON

**Populates:**
- `preference_summary` (engagement scores, diversity, traits)
- `category_preferences` (category-level preferences)
- `user_platform_presence` (platform usage tracking)

### 4.2 Build Derived Feature Tables
```bash
python scripts/07_build_derived_tables.py
```
**What it does:** Aggregates normalized data into feature tables

**Builds:**
- `user_interest_matrix` (unified interests across platforms)
- `user_profile_master` (demographics + preferences)
- `platform_audience_summary` (platform-level metrics)

---

## Phase 5: Run Analytics (2 minutes)

### 5.1 Calculate Cross-Platform Insights
```bash
python scripts/08_run_analytics.py
```
**What it does:** Computes analytics from normalized/derived tables (NO table creation)

**Populates:**
- `cross_platform_coherence` (user-level preference alignment)
- `platform_synergy_analysis` (media mix recommendations)
- `category_correlation` (content-to-commerce mappings)

### 5.2 Verify Data Quality
```bash
python scripts/09_diagnose_data.py
```
**What it does:** Checks data quality and shows statistics

**Expected Output:**
- Spotify users: ~33
- YouTube users: ~33
- Amazon users: ~33
- Multi-platform users: ~65
- Category correlations found

---

## Complete Flow Diagram

```
┌─────────────────────────────────────────────────────────┐
│ Phase 1: Generate Test Data (Optional)                  │
│ ├─ 01_generate_synthetic_data.py                       │
│ └─ 02_copy_synthetic_to_data.py                        │
└─────────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────────┐
│ Phase 2: Create Schemas                                  │
│ └─ 03_create_schema.py                                  │
└─────────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────────┐
│ Phase 3: Load Data                                       │
│ ├─ 04_load_preference_documents.py                      │
│ └─ 05_load_user_table.py                                │
└─────────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────────┐
│ Phase 4: Transform                                       │
│ ├─ 06_extract_normalized_tables.py                      │
│ └─ 07_build_derived_tables.py                           │
└─────────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────────┐
│ Phase 5: Analytics                                       │
│ ├─ 08_run_analytics.py                                  │
│ └─ 09_diagnose_data.py                                  │
└─────────────────────────────────────────────────────────┘
```

---

## Quick Reference

### First Time Setup
```bash
# 1. Install & Configure
pip install -r requirements.txt
# Edit config.py

# 2. Generate test data (optional)
python scripts/01_generate_synthetic_data.py
python scripts/02_copy_synthetic_to_data.py

# 3. Create schemas
python scripts/03_create_schema.py

# 4. Load data
python scripts/04_load_preference_documents.py
python scripts/05_load_user_table.py

# 5. Transform
python scripts/06_extract_normalized_tables.py
python scripts/07_build_derived_tables.py

# 6. Analytics
python scripts/08_run_analytics.py
python scripts/09_diagnose_data.py
```

### Daily Updates (New Data)
```bash
python scripts/04_load_preference_documents.py
python scripts/05_load_user_table.py
python scripts/06_extract_normalized_tables.py
python scripts/07_build_derived_tables.py
python scripts/08_run_analytics.py
```

---

## Testing Analytics

### Test Platform Synergy
```sql
SELECT * FROM `banza-e0219.preference_analytics.platform_synergy_analysis`
ORDER BY calculation_date DESC LIMIT 1;
```
**Expected:** Media mix percentages, synergy scores, reach metrics

### Test Category Correlation
```sql
SELECT * FROM `banza-e0219.preference_analytics.category_correlation`
WHERE correlation_coefficient >= 0.5
ORDER BY correlation_coefficient DESC
LIMIT 10;
```
**Expected:** Correlations like "Electronic → electronics", "fitness → sports_outdoors"

### Test User Profiles
```sql
SELECT * FROM `banza-e0219.preference_analytics.user_profile_master`
WHERE 'spotify' IN UNNEST(platforms) AND 'amazon' IN UNNEST(platforms)
LIMIT 10;
```
**Expected:** Users with demographics + preferences across platforms

---

## Success Criteria

✅ **After Phase 2:**
- All table schemas exist in BigQuery

✅ **After Phase 3:**
- `preference_documents` has 300 rows (100 users × 3 platforms)
- `users` has 100 rows

✅ **After Phase 4:**
- `preference_summary` has 300 rows
- `category_preferences` has rows
- `user_interest_matrix` has aggregated interests

✅ **After Phase 5:**
- `cross_platform_coherence` has ~65 multi-platform users
- `platform_synergy_analysis` has media mix recommendations
- `category_correlation` has content-to-commerce mappings

---

## Troubleshooting

**"No multi-platform users found"**
- Regenerate data: `python scripts/01_generate_synthetic_data.py`
- Reload: Run scripts 04-08

**"Table not found"**
- Run `python scripts/03_create_schema.py` first

**"No rows in users table"**
- Ensure `preference_documents` has data first
- Run `python scripts/05_load_user_table.py`

---

**Clean, structured, complete.**
