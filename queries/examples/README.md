# Example Analysis Queries

This folder contains **example SELECT queries** for exploring your data after the pipeline completes.

**Important:** These queries do NOT create tables. They are read-only examples for analysis.

---

## Available Example Queries

**Note:** These queries calculate analytics in real-time from derived tables. For a comprehensive analytics report, run `python scripts/08_run_analytics.py`

### example_analytics.sql
Collection of 10 ready-to-run analytical queries:
1. Platform reach and engagement overview
2. Multi-platform user distribution
3. Top categories per platform
4. Spotify to Amazon cross-sell
5. YouTube fitness to Amazon sports products
6. Gaming/tech segment analysis
7. Average age by platform
8. High-engagement multi-platform users
9. Platform audience summary
10. Top category correlations

### platform_synergy.sql
Media mix optimization queries calculated from derived tables:
- Platform reach metrics
- Synergy scores between platforms (overlap analysis)
- Budget allocation recommendations
- Engagement metrics

### category_correlation.sql
Content-to-commerce mapping queries calculated from derived tables:
- Category correlations across platforms
- Conversion rate analysis
- User overlap analysis
- Content-to-commerce pipeline insights

### cross_platform_summary.sql
High-level overview queries calculated from derived tables:
- Platform reach summary
- Multi-platform user coherence
- Cross-platform interest overlap
- Overall engagement metrics

---

## Usage

1. **Complete the pipeline first:**
   ```bash
   python scripts/01_generate_synthetic_data.py  # Optional
   python scripts/02_copy_synthetic_to_data.py   # Optional
   python scripts/03_create_schema.py
   python scripts/04_load_preference_documents.py
   python scripts/05_load_user_table.py
   python scripts/06_extract_normalized_tables.py
   python scripts/07_build_derived_tables.py
   python scripts/08_run_analytics.py
   ```

2. **Open any query file in BigQuery Console**

3. **Replace project/dataset if needed:**
   - Find: `banza-e0219.preference_analytics`
   - Replace with: `your-project.your-dataset`

4. **Run the queries**

---

## Notes

- These are **read-only SELECT queries**
- They do NOT modify or create tables
- Use them as templates for your own analysis
- All queries are tested with the synthetic data pipeline

---

**Happy analyzing!**

