#!/usr/bin/env python3
"""
Verify Normalized Tables
Runs verification queries to check extracted data
"""

import sys
from pathlib import Path
from google.cloud import bigquery
from google.oauth2 import service_account
import pandas as pd

# Add project root to path (go up two levels from utilities/ folder)
sys.path.append(str(Path(__file__).parent.parent.parent))
import config


def run_verification_query(client: bigquery.Client, query_name: str, query: str):
    """Run a single verification query and display results"""
    
    print("\n" + "=" * 80)
    print(f"Query: {query_name}")
    print("=" * 80)
    
    try:
        # Replace variables
        query = query.replace('${GCP_PROJECT_ID}', config.GCP_PROJECT_ID)
        query = query.replace('${GCP_DATASET_ID}', config.GCP_DATASET_ID)
        
        # Execute query
        df = client.query(query).to_dataframe()
        
        if df.empty:
            print("⚠ No results found")
        else:
            # Display results with pandas formatting
            pd.set_option('display.max_columns', None)
            pd.set_option('display.width', None)
            pd.set_option('display.max_colwidth', 50)
            print(df.to_string(index=False))
            print(f"\n({len(df)} rows)")
            
    except Exception as e:
        print(f"✗ Error executing query: {e}")


def main():
    """Main execution"""
    
    print("=" * 80)
    print("Verifying Normalized Tables")
    print("=" * 80)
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
    
    # Read verification queries
    sql_file = Path(__file__).parent.parent.parent / 'queries' / 'verification' / 'verify_normalized_tables.sql'
    
    if not sql_file.exists():
        print(f"✗ ERROR: SQL file not found: {sql_file}")
        return 1
    
    with open(sql_file, 'r', encoding='utf-8') as f:
        sql_content = f.read()
    
    # Parse queries (split by comments that start with "-- N.")
    queries = []
    current_query = []
    current_name = None
    
    for line in sql_content.split('\n'):
        stripped = line.strip()
        
        # Check if this is a query title comment
        if stripped.startswith('-- ') and '. ' in stripped:
            # Save previous query if exists
            if current_query and current_name:
                query_text = '\n'.join(current_query).strip()
                if query_text and not query_text.startswith('--'):
                    queries.append((current_name, query_text))
            
            # Start new query
            current_name = stripped.replace('--', '').strip()
            current_query = []
        elif stripped.startswith('-- ====='):
            # Skip separator lines
            continue
        elif stripped and not stripped.startswith('-- Run after'):
            # Add to current query
            current_query.append(line)
    
    # Add last query
    if current_query and current_name:
        query_text = '\n'.join(current_query).strip()
        if query_text and not query_text.startswith('--'):
            queries.append((current_name, query_text))
    
    print(f"Found {len(queries)} verification queries\n")
    
    # Run quick summary queries first (queries 1, 2, 4, 6, 9)
    priority_queries = [1, 2, 4, 6, 9]
    
    print("\n" + "█" * 80)
    print("SUMMARY QUERIES (Quick Overview)")
    print("█" * 80)
    
    for idx in priority_queries:
        if idx <= len(queries):
            name, query = queries[idx - 1]
            run_verification_query(client, f"{idx}. {name}", query)
    
    # Ask if user wants to see all queries
    print("\n" + "=" * 80)
    print(f"There are {len(queries) - len(priority_queries)} more detailed queries available.")
    print("=" * 80)
    
    try:
        response = input("\nRun all queries? (y/n): ").strip().lower()
        if response == 'y':
            print("\n" + "█" * 80)
            print("ALL VERIFICATION QUERIES")
            print("█" * 80)
            
            for idx, (name, query) in enumerate(queries, 1):
                if idx not in priority_queries:
                    run_verification_query(client, f"{idx}. {name}", query)
    except (EOFError, KeyboardInterrupt):
        print("\n\nSkipping detailed queries.")
    
    print("\n" + "=" * 80)
    print("✓ Verification complete!")
    print("=" * 80)
    
    return 0


if __name__ == "__main__":
    sys.exit(main())

