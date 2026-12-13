import pandas as pd
from .config import get_provider_dir

## Public functions to load Metrica Sports data
def load_metrica_events(game_id: int) -> pd.DataFrame:
    """Load Metrica Sports sample event CSV data for a given game ID."""
    # Construct the file path based on the game ID
    folder = f"Sample_Game_{game_id}"
    # Construct the file name based on the game ID
    file_name = f"Sample_Game_{game_id}_RawEventsData.csv"
    # Construct the full file path using the provider directory
    file_path = get_provider_dir("metrica") / folder / file_name
    return pd.read_csv(file_path)

# Public function to load Metrica Sports tracking data
def load_metrica_tracking(game_id: int, team: str) -> pd.DataFrame:
    """Load Metrica Sports tracking CSV data for 'Home' or 'Away' team."""
    folder = f"Sample_Game_{game_id}"
    file_name = f"Sample_Game_{game_id}_RawTrackingData_{team}_Team.csv"
    file_path = get_provider_dir("metrica") / folder / file_name
    return pd.read_csv(file_path, skiprows=2)