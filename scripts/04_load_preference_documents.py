#!/usr/bin/env python3
"""
Load Preference Documents into BigQuery
Loads raw JSON preference documents into preference_documents table
"""

import json
import sys
from pathlib import Path
from datetime import datetime
from google.cloud import bigquery
from google.oauth2 import service_account

# Add parent directory to path for config
sys.path.append(str(Path(__file__).parent.parent))
import config


def infer_platform(file_path: Path, default: str = "unknown") -> str:
    """Infer platform name from the file name when not provided in JSON."""
    name = file_path.name.lower()
    for platform in ("spotify", "youtube", "amazon"):
        if platform in name:
            return platform
    return default

def load_preference_document(file_path: Path, client: bigquery.Client):
    """Load a single preference document into BigQuery"""
    
    print(f"Loading: {file_path.name}")
    
    # Read JSON file
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Extract metadata
    user_id = data.get('user_id', 'unknown')
    platform = data.get('platform') or infer_platform(file_path)
    if 'platform' not in data or not data['platform']:
        data['platform'] = platform
    created_at_str = data.get('created_at', datetime.now().isoformat())
    
    # Parse dates
    try:
        created_at = datetime.fromisoformat(created_at_str.replace('Z', '+00:00'))
        document_date = created_at.date()
    except:
        created_at = datetime.now()
        document_date = datetime.now().date()
    
    # Generate document ID
    document_id = f"{platform}_{user_id}_{document_date.isoformat()}"
    
    # Extract data quality if available
    data_quality = None
    if 'raw_data_summary' in data:
        data_quality = data['raw_data_summary'].get('data_quality')
    
    # Prepare row data
    row = {
        'document_id': document_id,
        'user_id': user_id,
        'platform': platform,
        'document_date': document_date.isoformat(),
        'raw_json': json.dumps(data),
        'created_at': created_at.isoformat(),
        'updated_at': data.get('updated_at', created_at_str).replace('Z', '+00:00'),
        'data_quality': data_quality
    }
    
    # Insert into BigQuery
    table_id = f"{config.GCP_PROJECT_ID}.{config.GCP_DATASET_ID}.preference_documents"
    table = client.get_table(table_id)
    
    errors = client.insert_rows_json(table, [row])
    if errors:
        print(f"ERROR loading {file_path.name}: {errors}")
        return False
    
    print(f"✓ Successfully loaded {file_path.name}")
    return True


def main():
    """Main execution function"""
    
    print("=" * 60)
    print("Loading Preference Documents into BigQuery")
    print("=" * 60)
    
    # Initialize BigQuery client
    print(f"\nConnecting to BigQuery...")
    print(f"Project: {config.GCP_PROJECT_ID}")
    print(f"Dataset: {config.GCP_DATASET_ID}")
    
    try:
        credentials = service_account.Credentials.from_service_account_file(
            config.GCP_SERVICE_ACCOUNT_KEY
        )
        client = bigquery.Client(
            project=config.GCP_PROJECT_ID,
            credentials=credentials
        )
        print("✓ Connected successfully\n")
    except Exception as e:
        print(f"✗ ERROR: Failed to connect to BigQuery: {e}")
        return 1
    
    # Find all JSON files in data directory
    json_files = list(config.DATA_DIR.glob('*preferences*.json'))
    
    if not json_files:
        print(f"✗ No preference JSON files found in {config.DATA_DIR}")
        return 1
    
    print(f"Found {len(json_files)} preference files:\n")
    
    # Load each file
    success_count = 0
    for json_file in json_files:
        if load_preference_document(json_file, client):
            success_count += 1
    
    print("\n" + "=" * 60)
    print(f"Loading complete: {success_count}/{len(json_files)} files loaded")
    print("=" * 60)
    
    return 0 if success_count == len(json_files) else 1


if __name__ == "__main__":
    sys.exit(main())

