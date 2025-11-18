#!/usr/bin/env python3
"""
Create BigQuery Schema Programmatically
Executes schema creation SQL without needing BigQuery Console
"""

import sys
from pathlib import Path
from google.cloud import bigquery
from google.oauth2 import service_account

sys.path.append(str(Path(__file__).parent.parent))
import config


def create_schema():
    """Create BigQuery schema by executing SQL file"""
    
    print("=" * 60)
    print("Creating BigQuery Schema")
    print("=" * 60)
    print(f"Project: {config.GCP_PROJECT_ID}")
    print(f"Dataset: {config.GCP_DATASET_ID}\n")
    
    try:
        credentials = service_account.Credentials.from_service_account_file(
            config.GCP_SERVICE_ACCOUNT_KEY
        )
        client = bigquery.Client(
            project=config.GCP_PROJECT_ID,
            credentials=credentials
        )
        print("✓ Connected to BigQuery\n")
    except Exception as e:
        print(f"✗ ERROR: Failed to connect: {e}")
        return 1
    
    # Read and execute SQL files in order (now stored under queries)
    project_root = Path(__file__).parent.parent
    sql_files = [
        project_root / 'queries' / '01_create_core_schemas.sql',
        project_root / 'queries' / '02_create_normalized_schemas.sql',
        project_root / 'queries' / '03_create_derived_schemas.sql',
        project_root / 'queries' / '04_create_analytics_schemas.sql'
    ]
    
    all_statements = []
    
    for sql_file in sql_files:
        if not sql_file.exists():
            print(f"✗ ERROR: SQL file not found: {sql_file}")
            return 1
        
        print(f"Reading {sql_file.name}...")
        
        with open(sql_file, 'r', encoding='utf-8') as f:
            sql_content = f.read()
        
        # Replace variables
        sql_content = sql_content.replace('${GCP_PROJECT_ID}', config.GCP_PROJECT_ID)
        sql_content = sql_content.replace('${GCP_DATASET_ID}', config.GCP_DATASET_ID)
        
        # Split into individual statements for this file
        file_statements = []
        current_statement = []
        
        for line in sql_content.split('\n'):
            # Skip comments and empty lines at start
            stripped = line.strip()
            if not stripped or stripped.startswith('--'):
                if current_statement:
                    current_statement.append(line)
                continue
            
            current_statement.append(line)
            
            # Check if statement ends (semicolon followed by optional whitespace)
            if stripped.endswith(';'):
                statement = '\n'.join(current_statement).strip()
                if statement and not statement.startswith('--'):
                    file_statements.append(statement)
                current_statement = []
        
        all_statements.extend(file_statements)
        print(f"  Parsed {len(file_statements)} statements from {sql_file.name}\n")
    
    # Execute each statement
    print(f"Executing {len(all_statements)} SQL statements...\n")
    
    success_count = 0
    for i, statement in enumerate(all_statements, 1):
        if not statement or statement.startswith('--'):
            continue
        
        try:
            # Remove trailing semicolon if present
            statement = statement.rstrip(';').strip()
            if not statement:
                continue
            
            print(f"[{i}/{len(all_statements)}] Executing statement...")
            
            job = client.query(statement)
            job.result()  # Wait for completion
            
            # Extract table name if CREATE TABLE
            if 'CREATE TABLE' in statement.upper() or 'CREATE SCHEMA' in statement.upper():
                if 'CREATE TABLE' in statement.upper():
                    # Try to extract table name
                    parts = statement.split()
                    for j, part in enumerate(parts):
                        if part.upper() == 'TABLE' and j + 1 < len(parts):
                            table_name = parts[j + 1].replace('`', '').split('.')[-1]
                            print(f"  ✓ Created table: {table_name}")
                elif 'CREATE SCHEMA' in statement.upper():
                    print(f"  ✓ Created dataset: {config.GCP_DATASET_ID}")
            
            success_count += 1
            
        except Exception as e:
            # Check if it's a "already exists" error (that's OK)
            error_msg = str(e).lower()
            if 'already exists' in error_msg or 'duplicate' in error_msg:
                print(f"  ⚠ Already exists (skipping)")
                success_count += 1
            else:
                print(f"  ✗ Error: {e}")
                print(f"  Statement: {statement[:100]}...")
    
    print("\n" + "=" * 60)
    print(f"Schema creation complete: {success_count}/{len(all_statements)} statements executed")
    print("=" * 60)
    
    # Verify tables were created
    print("\nVerifying tables...")
    try:
        dataset_ref = client.dataset(config.GCP_DATASET_ID)
        tables = list(client.list_tables(dataset_ref))
        
        if tables:
            print(f"\n✓ Found {len(tables)} tables:")
            for table in tables:
                print(f"  - {table.table_id}")
        else:
            print("⚠ No tables found. Check for errors above.")
    except Exception as e:
        print(f"⚠ Could not verify tables: {e}")
    
    return 0 if success_count == len(all_statements) else 1


def main():
    """Main execution"""
    return create_schema()


if __name__ == "__main__":
    sys.exit(main())

