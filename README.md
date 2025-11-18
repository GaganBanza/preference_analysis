# Cross-Platform Preference Analytics

**Analyze user preferences across Spotify, YouTube, and Amazon to get marketing insights and media mix recommendations.**

---

## 🎯 What This Does

Takes preference JSON files from 3 platforms → Loads into BigQuery → Calculates analytics → Provides insights

**Key Analytics:**
- **Platform Synergy**: Audience overlap across platforms
- **Media Mix Optimization**: Optimal budget allocation (e.g., 40% Spotify, 35% YouTube, 25% Amazon)
- **Category Correlations**: Content-to-commerce mapping (e.g., Gaming videos → Gaming accessories)
- **User Coherence**: Preference consistency across platforms

---

## 📦 What You Get

### Data Tables (Organized by Layer)

**Raw Layer:**
- `preference_documents` - Complete JSON from all platforms
- `users` - User demographics

**Normalized Layer:**
- `preference_summary` - Per-user, per-platform metrics
- `category_preferences` - Category-level preferences
- `user_platform_presence` - Platform usage tracking

**Derived Layer:**
- `user_interest_matrix` - Unified interests across platforms
- `user_profile_master` - Demographics + preferences
- `platform_audience_summary` - Platform-level aggregates

**Analytics Layer:**
- `cross_platform_coherence` - User preference alignment
- `platform_synergy_analysis` - Media mix recommendations
- `category_correlation` - Content-to-commerce mappings

---

## 🚀 Quick Start (9 Steps)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure
Edit `config.py`:
```python
GCP_PROJECT_ID = 'banza-e0219'
GCP_DATASET_ID = 'preference_analytics'
GCP_SERVICE_ACCOUNT_KEY = 'service-account-key.json'
```

### 3-4. Generate Test Data (Optional)
```bash
python scripts/01_generate_synthetic_data.py
python scripts/02_copy_synthetic_to_data.py
```

### 5. Create All Schemas
```bash
python scripts/03_create_schema.py
```

### 6-7. Load Data
```bash
python scripts/04_load_preference_documents.py
python scripts/05_load_user_table.py
```

### 8-9. Transform & Analyze
```bash
python scripts/06_extract_normalized_tables.py
python scripts/07_build_derived_tables.py
python scripts/08_run_analytics.py
```

---

## 📁 Project Structure

```
preference_analysis/
├── scripts/                          # Pipeline scripts (run 01-09 in order)
│   ├── 01_generate_synthetic_data.py    # Generate test data
│   ├── 02_copy_synthetic_to_data.py      # Stage data
│   ├── 03_create_schema.py               # Create all table schemas
│   ├── 04_load_preference_documents.py   # Load raw JSON
│   ├── 05_load_user_table.py             # Load demographics
│   ├── 06_extract_normalized_tables.py   # Build normalized tables
│   ├── 07_build_derived_tables.py        # Build feature tables
│   ├── 08_run_analytics.py               # Calculate insights
│   └── 09_diagnose_data.py               # Verify quality
│
├── queries/                          # Example SQL queries
│   ├── create_schema.sql
│   ├── platform_synergy.sql
│   ├── category_correlation.sql
│   └── example_analytics.sql
│
├── data/                             # Your JSON preference files
│   └── synthetic/                    # Generated test data
│
├── config.py                         # Configuration
├── requirements.txt                  # Python dependencies
│
└── Documentation:
    ├── START_HERE.md                 # Quick start guide
    ├── README.md                     # This file
    ├── IMPLEMENTATION_GUIDE.md       # Detailed walkthrough
    └── WHAT_EACH_COMPONENT_DOES.md   # Component explanations
```

---

## 🔄 Pipeline Phases

### Phase 1: Generate (Optional)
Create 100 synthetic users with realistic cross-platform correlations

### Phase 2: Schema
Create ALL BigQuery table schemas (empty)

### Phase 3: Load
Load raw JSON + generate user demographics

### Phase 4: Transform
Extract normalized tables → Build derived features

### Phase 5: Analytics
Calculate cross-platform insights (NO table creation)

---

## 📊 Example Queries

### Get Media Mix Recommendation
```sql
SELECT 
  recommended_spotify_pct,
  recommended_youtube_pct,
  recommended_amazon_pct,
  reach_amplification_factor
FROM `banza-e0219.preference_analytics.platform_synergy_analysis`
ORDER BY calculation_date DESC
LIMIT 1;
```

### Find Category Correlations
```sql
SELECT 
  source_platform,
  source_category,
  target_platform,
  target_category,
  correlation_coefficient,
  user_overlap_count
FROM `banza-e0219.preference_analytics.category_correlation`
WHERE correlation_coefficient >= 0.5
ORDER BY correlation_coefficient DESC
LIMIT 10;
```

### Get User Profiles
```sql
SELECT 
  user_id,
  age,
  city,
  country,
  platforms,
  interests
FROM `banza-e0219.preference_analytics.user_profile_master`
WHERE ARRAY_LENGTH(platforms) >= 2  -- Multi-platform users
LIMIT 10;
```

---

## 🧪 Testing

### 1. Generate & Load Test Data
```bash
python scripts/01_generate_synthetic_data.py
python scripts/02_copy_synthetic_to_data.py
python scripts/03_create_schema.py
python scripts/04_load_preference_documents.py
python scripts/05_load_user_table.py
```

### 2. Transform & Analyze
```bash
python scripts/06_extract_normalized_tables.py
python scripts/07_build_derived_tables.py
python scripts/08_run_analytics.py
```

### 3. Verify
```bash
python scripts/09_diagnose_data.py
```

**Expected Results:**
- ✅ 100 users total
- ✅ ~65 multi-platform users
- ✅ Platform synergy scores
- ✅ Category correlations found

---

## 🎓 Understanding the Analytics

### Platform Synergy
**What:** Measures audience overlap between platforms  
**Use:** Optimize media spend  
**Example:** "65% of Spotify users also use YouTube"

### Category Correlation
**What:** Maps content consumption to product purchases  
**Use:** Content-to-commerce pipeline  
**Example:** "fitness videos → 68% correlation → sports_outdoors products"

### Media Mix Optimization
**What:** Budget allocation recommendations  
**Use:** Campaign planning  
**Example:** "40% Spotify, 35% YouTube, 25% Amazon"

---

## 🐛 Troubleshooting

**"No multi-platform users found"**
- Run scripts 01-08 in order

**"Table not found"**
- Run `03_create_schema.py` first

**"No data in users table"**
- Ensure `04_load_preference_documents.py` ran successfully
- Then run `05_load_user_table.py`

---

## 📚 Dependencies

```bash
pip install -r requirements.txt
```

**Required:**
- `google-cloud-bigquery>=3.11.0`

---

## 📝 Documentation

- **`START_HERE.md`** - Quick start guide (read this first!)
- **`IMPLEMENTATION_GUIDE.md`** - Step-by-step walkthrough
- **`WHAT_EACH_COMPONENT_DOES.md`** - Simple explanations
- **`README.md`** - This file (project overview)

---

**Clean structure. Clear pipeline. Complete analytics.**
