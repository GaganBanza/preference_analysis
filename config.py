"""
Configuration Template
Copy this file to config.py and update with your GCP details
"""

import os
from pathlib import Path

from dotenv import load_dotenv

# Load variables from .env if present
load_dotenv()

# ============================================================================
# GCP Configuration
# ============================================================================
GCP_PROJECT_ID = os.getenv('GCP_PROJECT_ID', 'your-project-id')  # UPDATE THIS
GCP_DATASET_ID = os.getenv('GCP_DATASET_ID', 'preference_analytics')  # Can keep default
GCP_SERVICE_ACCOUNT_KEY = os.getenv('GCP_SERVICE_ACCOUNT_KEY', 'G:\\Banza\\preference_analysis\\service-account-key.json')
# ============================================================================
# Directory Paths
# ============================================================================
DATA_DIR = Path(__file__).parent / 'data'
SCRIPTS_DIR = Path(__file__).parent / 'scripts'
QUERIES_DIR = Path(__file__).parent / 'queries'

# Ensure directories exist
DATA_DIR.mkdir(exist_ok=True)
SCRIPTS_DIR.mkdir(exist_ok=True)
QUERIES_DIR.mkdir(exist_ok=True)

# ============================================================================
# BigQuery Settings
# ============================================================================
BQ_LOCATION = os.getenv('BQ_LOCATION', 'US')  # Change if needed (e.g., 'EU', 'asia-northeast1')

