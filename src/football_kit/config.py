import os
from pathlib import Path
from dotenv import load_dotenv
# Load environment variables from .env file in the package root
PACKAGE_ROOT = Path(__file__).resolve().parents[2]
load_dotenv()
load_dotenv(PACKAGE_ROOT / ".env")

# Define functions to get data directories
def get_data_dir() -> Path:
    """Return the root directory containing all football datasets."""
    # Check for FOOTBALL_DATA_DIR environment variable, otherwise default to ~/football_datasets
    env_path = os.getenv("FOOTBALL_DATA_DIR")
    if env_path:
        return Path(env_path)
    return Path.home() / "football_datasets"

#   Define function to get provider-specific directories
def get_provider_dir(provider: str) -> Path:
    """Return the directory path for a specific data provider (e.g. 'statsbomb')."""
    return get_data_dir() / provider.lower().strip()