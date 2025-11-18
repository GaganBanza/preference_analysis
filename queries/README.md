# Queries Folder

This folder contains SQL files organized by purpose:

---

## 📋 Schema Creation Files (01-04)

These files **create table schemas** in BigQuery. They are executed automatically by `scripts/03_create_schema.py` in order:

### 01_create_core_schemas.sql
Creates foundation tables:
- Dataset (if not exists)
- `preference_documents` (raw JSON storage)
- `users` (demographics)

### 02_create_normalized_schemas.sql
Creates normalized metric tables:
- `preference_summary` (per-user, per-platform metrics)
- `category_preferences` (category-level preferences)
- `user_platform_presence` (platform usage tracking)

### 03_create_derived_schemas.sql
Creates derived feature tables:
- `user_interest_matrix` (unified interests)
- `user_profile_master` (demographics + preferences)
- `platform_audience_summary` (platform aggregates)

### 04_create_analytics_schemas.sql
Creates analytics result tables:
- `cross_platform_coherence` (user preference alignment)
- `platform_synergy_analysis` (media mix optimization)
- `category_correlation` (content-to-commerce mappings)

**Run automatically:**
```bash
python scripts/03_create_schema.py
```

---

## 📊 Example Analysis Queries (examples/ folder)

The `examples/` subfolder contains **SELECT queries** for exploring data after your pipeline runs.

**These do NOT create tables** - they are read-only examples.

Available examples:
- `example_analytics.sql` - 10 ready-to-run analytical queries
- `platform_synergy.sql` - Media mix optimization queries
- `category_correlation.sql` - Content-to-commerce insights
- `cross_platform_summary.sql` - High-level overview queries

**Usage:**
1. Complete the pipeline (scripts 03-08)
2. Open any example query in BigQuery Console
3. Run it to explore your data

See `examples/README.md` for details.

---

## Structure

```
queries/
├── 01_create_core_schemas.sql          # Creates raw & master tables
├── 02_create_normalized_schemas.sql    # Creates normalized tables
├── 03_create_derived_schemas.sql       # Creates derived tables
├── 04_create_analytics_schemas.sql     # Creates analytics tables
├── README.md                            # This file
│
└── examples/                            # Example SELECT queries
    ├── README.md
    ├── example_analytics.sql
    ├── platform_synergy.sql
    ├── category_correlation.sql
    └── cross_platform_summary.sql
```

---

## Key Difference

| Type | Purpose | Contains | Executed By |
|------|---------|----------|-------------|
| **Schema files (01-04)** | Create table structures | `CREATE TABLE` statements | `scripts/03_create_schema.py` (automatic) |
| **Example queries (examples/)** | Explore data | `SELECT` statements | You (manual, in BigQuery Console) |

---

**Clean separation: Schema creation vs Data analysis**
