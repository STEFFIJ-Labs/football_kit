import json
import pandas as pd
from .config import get_provider_dir

## Public functions to load Wyscout data
def load_wyscout_events(competition: str) -> pd.DataFrame:
    """Load Wyscout open event JSON data for a given competition."""
    # Construct the file path based on the competition
    file_path = get_provider_dir("wyscout") / f"events_{competition}.json"
    # Read the JSON file and convert it to a pandas DataFrame
    with open(file_path, encoding="utf-8") as f:
        return pd.DataFrame(json.load(f))


def load_wyscout_matches(competition: str) -> pd.DataFrame:
    """Load Wyscout open match metadata for a given competition."""
    file_path = get_provider_dir("wyscout") / f"matches_{competition}.json"
    with open(file_path, encoding="utf-8") as f:
        return pd.DataFrame(json.load(f))