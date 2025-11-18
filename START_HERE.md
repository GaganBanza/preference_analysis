# 🚀 START HERE - Cross-Platform Analytics

## What This Project Does

**Input:** JSON preference files (Spotify, YouTube, Amazon)  
**Process:** Load → Normalize → Analyze  
**Output:** Marketing insights (media mix, correlations, recommendations)

---

## Complete Pipeline (Correct Execution Order)

```
┌─────────────────────────────────────────────────────────────┐
│ PHASE 1: GENERATE TEST DATA (Optional)                      │
│ ├─ 01_generate_synthetic_data.py   → Generate 100 test users│
│ └─ 02_copy_synthetic_to_data.py    → Copy to data/ folder  │
└─────────────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────────────┐
│ PHASE 2: CREATE ALL SCHEMAS                                 │
│ └─ 03_create_schema.py              → Create all tables     │
│                                                              │
│ Creates schemas for:                                         │
│ - preference_documents (raw)                                 │
│ - users (demographics)                                       │
│ - preference_summary, category_preferences (normalized)      │
│ - user_interest_matrix, user_profile_master (derived)       │
│ - cross_platform_coherence, platform_synergy (analytics)    │
└─────────────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────────────┐
│ PHASE 3: LOAD RAW & USER DATA                               │
│ ├─ 04_load_preference_documents.py → Load JSON files        │
│ └─ 05_load_user_table.py           → Generate demographics  │
└─────────────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────────────┐
│ PHASE 4: BUILD NORMALIZED & DERIVED TABLES                  │
│ ├─ 06_extract_normalized_tables.py → Build normalized data  │
│ └─ 07_build_derived_tables.py      → Build feature tables   │
└─────────────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────────────┐
│ PHASE 5: RUN ANALYTICS                                       │
│ ├─ 08_run_analytics.py              → Calculate insights    │
│ └─ 09_diagnose_data.py              → Verify data quality   │
└─────────────────────────────────────────────────────────────┘
```

---

## Quick Start Commands

### First Time Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Configure (edit config.py with your GCP details)
# GCP_PROJECT_ID = 'your-project-id'
# GCP_DATASET_ID = 'preference_analytics'

# 3. Generate test data (optional)
python scripts/01_generate_synthetic_data.py
python scripts/02_copy_synthetic_to_data.py

# 4. Create all schemas
python scripts/03_create_schema.py

# 5. Load raw data
python scripts/04_load_preference_documents.py

# 6. Load user demographics
python scripts/05_load_user_table.py

# 7. Build normalized tables + unified interest matrix
python scripts/06_extract_normalized_tables.py

# 8. Build derived feature tables
python scripts/07_build_derived_tables.py

# 9. Run analytics
python scripts/08_run_analytics.py

# 10. Verify (optional)
python scripts/09_diagnose_data.py
```

---

## What Each Script Does

| # | Script | Phase | What It Does |
|---|--------|-------|--------------|
| 01 | `generate_synthetic_data.py` | Generate | Creates 100 test users with realistic correlations |
| 02 | `copy_synthetic_to_data.py` | Generate | Copies synthetic files to data/ folder |
| 03 | `create_schema.py` | Schema | Creates ALL table schemas in BigQuery |
| 04 | `load_preference_documents.py` | Load | Loads JSON → preference_documents table |
| 05 | `load_user_table.py` | Load | Generates synthetic demographics → users table |
| 06 | `extract_normalized_tables.py` | Transform | Extracts metrics → normalized tables |
| 07 | `build_derived_tables.py` | Transform | Builds feature tables (interest matrix, profiles) |
| 08 | `run_analytics.py` | Analytics | Calculates cross-platform insights |
| 09 | `diagnose_data.py` | Verify | Data quality checks |

---

## Clean Separation of Concerns

### ✅ Schema Layer (Phase 2)
- **Script:** `03_create_schema.py`
- **Creates:** ALL table schemas (empty tables)
- **Run:** Once per environment

### ✅ Data Loading Layer (Phase 3)
- **Scripts:** `04_load_preference_documents.py`, `05_load_user_table.py`
- **Loads:** Raw preference JSON + synthetic user demographics
- **Run:** After each new data batch

### ✅ Transformation Layer (Phase 4)
- **Scripts:** `06_extract_normalized_tables.py`, `07_build_derived_tables.py`
- **Builds:** Normalized metrics + derived features
- **Run:** After loading new data

### ✅ Analytics Layer (Phase 5)
- **Script:** `08_run_analytics.py`
- **Computes:** Cross-platform insights (NO table creation)
- **Run:** After transformations complete

---

## Documentation Files

- **`START_HERE.md`** (this file) - Quick start guide
- **`README.md`** - Project overview
- **`IMPLEMENTATION_GUIDE.md`** - Detailed walkthrough
- **`WHAT_EACH_COMPONENT_DOES.md`** - Component explanations

---

**That's it!** Follow the numbered scripts 01-09 in order.
