# What Each Component Does

## 📊 The Big Picture

```
Synthetic Data → Schema Creation → Data Loading → Transformation → Analytics
```

---

## 🗂️ Scripts (In Execution Order)

### Phase 1: Generate Test Data (Optional)

| Script | What It Does | Output |
|--------|-------------|--------|
| **01_generate_synthetic_data.py** | Creates 100 synthetic users with realistic preferences across Spotify, YouTube, Amazon | 300 JSON files in `data/synthetic/` |
| **02_copy_synthetic_to_data.py** | Copies synthetic files to main data directory | JSON files ready in `data/` |

---

### Phase 2: Create Schemas

| Script | What It Does | Output |
|--------|-------------|--------|
| **03_create_schema.py** | Creates ALL BigQuery table schemas (no data) | Empty tables ready for data |

**Tables Created:**
- `preference_documents` (raw JSON storage)
- `users` (demographics)
- `preference_summary`, `category_preferences`, `user_platform_presence` (normalized)
- `user_interest_matrix`, `user_profile_master`, `platform_audience_summary` (derived)
- `cross_platform_coherence`, `platform_synergy_analysis`, `category_correlation` (analytics)

---

### Phase 3: Load Data

| Script | What It Does | Output |
|--------|-------------|--------|
| **04_load_preference_documents.py** | Loads JSON files into `preference_documents` table | Raw preference data in BigQuery |
| **05_load_user_table.py** | Reads distinct user_ids from preferences, generates synthetic demographics | `users` table populated |

---

### Phase 4: Transform Data

| Script | What It Does | Output |
|--------|-------------|--------|
| **06_extract_normalized_tables.py** | Extracts metrics from raw JSON and populates normalized tables | `preference_summary`, `category_preferences`, `user_platform_presence` filled |
| **07_build_derived_tables.py** | Builds derived feature tables by aggregating normalized data | `user_interest_matrix`, `user_profile_master`, `platform_audience_summary` built |

---

### Phase 5: Run Analytics

| Script | What It Does | Output |
|--------|-------------|--------|
| **08_run_analytics.py** | Calculates cross-platform analytics (coherence, synergy, correlations) | `cross_platform_coherence`, `platform_synergy_analysis`, `category_correlation` populated |
| **09_diagnose_data.py** | Checks data quality, counts, and completeness | Console report with statistics |

---

## 📋 Tables & What They Store

### Raw Layer
- **`preference_documents`** - Complete JSON documents from all platforms

### Master Data Layer
- **`users`** - User demographics (age, city, country, gender, income)

### Normalized Layer
- **`preference_summary`** - Per-user, per-platform metrics (engagement, diversity, traits)
- **`category_preferences`** - Per-user, per-platform category preferences
- **`user_platform_presence`** - Which platforms each user uses

### Derived Layer (Feature Engineering)
- **`user_interest_matrix`** - Aggregated interests across all platforms per user
- **`user_profile_master`** - Unified user profile (demographics + preferences)
- **`platform_audience_summary`** - Platform-level audience metrics

### Analytics Layer
- **`cross_platform_coherence`** - How consistent users are across platforms
- **`platform_synergy_analysis`** - Media mix recommendations, platform overlap
- **`category_correlation`** - Content-to-commerce mappings

---

## 🔄 Data Flow

```
1. JSON Files (data/)
   ↓
2. Load (04) → preference_documents
   ↓
3. Generate (05) → users
   ↓
4. Extract (06) → preference_summary, category_preferences, user_platform_presence
   ↓
5. Derive (07) → user_interest_matrix, user_profile_master, platform_audience_summary
   ↓
6. Analyze (08) → cross_platform_coherence, platform_synergy_analysis, category_correlation
   ↓
7. Query → Get insights
```

---

## 🎯 What You Get From Each Phase

### After Phase 2 (Schema Creation)
✅ All BigQuery tables exist (empty)

### After Phase 3 (Data Loading)
✅ Raw preferences + user demographics loaded

### After Phase 4 (Transformation)
✅ Normalized metrics + derived features ready

### After Phase 5 (Analytics)
✅ Cross-platform insights calculated

---

## 💡 Key Insights You Can Get

1. **"What's the optimal media mix?"**
   → Query `platform_synergy_analysis`

2. **"Which content drives purchases?"**
   → Query `category_correlation`

3. **"How many users are on multiple platforms?"**
   → Query `cross_platform_coherence`

4. **"What are top categories per platform?"**
   → Query `category_preferences` or `user_interest_matrix`

5. **"Show me user profiles with demographics"**
   → Query `user_profile_master`

---

## 🚀 Quick Commands

**Complete Pipeline:**
```bash
# Generate test data
python scripts/01_generate_synthetic_data.py
python scripts/02_copy_synthetic_to_data.py

# Create schemas
python scripts/03_create_schema.py

# Load data
python scripts/04_load_preference_documents.py
python scripts/05_load_user_table.py

# Transform data
python scripts/06_extract_normalized_tables.py
python scripts/07_build_derived_tables.py

# Run analytics
python scripts/08_run_analytics.py

# Verify
python scripts/09_diagnose_data.py
```

**Daily Updates (New Data):**
```bash
python scripts/04_load_preference_documents.py
python scripts/05_load_user_table.py
python scripts/06_extract_normalized_tables.py
python scripts/07_build_derived_tables.py
python scripts/08_run_analytics.py
```

---

**Clear structure. No confusion.**
