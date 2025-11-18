# Queries Folder Structure

## ✅ Complete Reorganization

The `queries/` folder has been restructured to match the pipeline phases with clean separation.

---

## 📂 New Structure

```
queries/
├── 01_create_core_schemas.sql          # Raw & master data tables (CREATE TABLE)
├── 02_create_normalized_schemas.sql    # Normalized metrics tables (CREATE TABLE)
├── 03_create_derived_schemas.sql       # Derived feature tables (CREATE TABLE)
├── 04_create_analytics_schemas.sql     # Analytics result tables (CREATE TABLE)
├── README.md                            # Query folder documentation
│
└── examples/                            # Example SELECT queries (read-only)
    ├── README.md
    ├── example_analytics.sql            # 10 ready-to-run queries
    ├── platform_synergy.sql             # Media mix queries
    ├── category_correlation.sql         # Content-to-commerce queries
    └── cross_platform_summary.sql       # Overview queries
```

---

## 🎯 Schema Files (01-04)

### 01_create_core_schemas.sql
**Purpose:** Foundation tables for raw and master data

**Creates:**
- Dataset (if not exists)
- `preference_documents` (raw JSON storage)
- `users` (demographics master)

**Used by:** Phase 2 (Schema Creation)

---

### 02_create_normalized_schemas.sql
**Purpose:** Tables for extracted metrics

**Creates:**
- `preference_summary` (per-user, per-platform metrics)
- `category_preferences` (category-level preferences)
- `user_platform_presence` (platform usage tracking)

**Used by:** Phase 2 (Schema Creation)

---

### 03_create_derived_schemas.sql
**Purpose:** Feature engineering tables

**Creates:**
- `user_interest_matrix` (unified interests across platforms)
- `user_profile_master` (demographics + preferences combined)
- `platform_audience_summary` (platform-level aggregates)

**Used by:** Phase 2 (Schema Creation)

---

### 04_create_analytics_schemas.sql
**Purpose:** Analytics result tables

**Creates:**
- `cross_platform_coherence` (user preference alignment)
- `platform_synergy_analysis` (media mix optimization)
- `category_correlation` (content-to-commerce mappings)

**Used by:** Phase 2 (Schema Creation)

---

## 🔄 Execution

### Automatic (Recommended)
```bash
python scripts/03_create_schema.py
```
This script automatically:
1. Reads all 4 schema files (01-04)
2. Replaces variables (${GCP_PROJECT_ID}, ${GCP_DATASET_ID})
3. Executes statements in order
4. Verifies table creation

### Manual (BigQuery Console)
```sql
-- 1. Edit variables in each file
-- 2. Run in order:
--    01_create_core_schemas.sql
--    02_create_normalized_schemas.sql
--    03_create_derived_schemas.sql
--    04_create_analytics_schemas.sql
```

---

## 📊 Example Analysis Queries (queries/examples/)

These are **read-only SELECT queries** in the `examples/` subfolder that you can run in BigQuery Console after the pipeline completes:

- **example_analytics.sql**: 10 pre-built SELECT queries for common analytics
- **platform_synergy.sql**: Media mix optimization SELECT queries
- **category_correlation.sql**: Content-to-commerce SELECT queries
- **cross_platform_summary.sql**: High-level overview SELECT queries

**Important:** These do NOT create tables - they only query existing data for insights.

---

## ✨ Key Improvements

### Before
- ❌ Single monolithic `create_schema.sql` (290 lines)
- ❌ Mixed concerns (raw, normalized, derived, analytics all together)
- ❌ Hard to understand which tables belong to which phase
- ❌ No clear execution order

### After
- ✅ 4 organized schema files (01-04) matching pipeline phases
- ✅ Clear separation: core → normalized → derived → analytics
- ✅ Each file creates tables for ONE specific layer
- ✅ Execution order is explicit (01, 02, 03, 04)
- ✅ Example queries moved to `examples/` subfolder
- ✅ Clear distinction: CREATE TABLE vs SELECT queries
- ✅ README documentation in both folders

---

## 🎓 Understanding the Layers

```
01: Core        → preference_documents, users
                  (Direct data loading)

02: Normalized  → preference_summary, category_preferences, user_platform_presence
                  (Extracted from raw JSON)

03: Derived     → user_interest_matrix, user_profile_master, platform_audience_summary
                  (Aggregated from normalized)

04: Analytics   → cross_platform_coherence, platform_synergy_analysis, category_correlation
                  (Computed insights)
```

Each layer builds on the previous one, creating a clean data architecture.

---

**Clean SQL organization matching your clean Python pipeline!**

