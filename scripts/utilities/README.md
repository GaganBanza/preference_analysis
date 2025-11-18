# Utility Scripts

This folder contains helper and verification scripts that support the main data pipeline but are not part of the core workflow.

## Files

- **verify_normalized_tables.py** - Interactive script to verify data extracted into normalized tables
- **verify_derived_tables.py** - Interactive script to verify derived table data quality

## Usage

These scripts are optional and used for:
- Data verification and quality checks
- Debugging and troubleshooting
- Ad-hoc data exploration
- Testing and validation

They can be run independently without affecting the main pipeline defined in `START_HERE.md`.

## Running Utility Scripts

```bash
# From project root

# Verify normalized tables
python scripts/utilities/verify_normalized_tables.py

# Verify derived tables
python scripts/utilities/verify_derived_tables.py
```

Note: These scripts still require proper configuration (credentials, project ID, etc.) as defined in `config.py`.

