import json
import pandas as pd
from .config import get_provider_dir

# Helper function to read JSON files
def _read_json(relative_path: str):
    """Read a UTF-8 JSON file inside the StatsBomb directory."""
    file_path = get_provider_dir("statsbomb") / relative_path
    with open(file_path, encoding="utf-8") as f:
        return json.load(f)

# Public functions to load StatsBomb data
def load_competitions() -> pd.DataFrame:
    """Load StatsBomb competitions catalog as a pandas DataFrame."""
    return pd.DataFrame(_read_json("competitions.json"))

# Load matches for a given competition and season ID
def load_matches(competition_id: int, season_id: int) -> pd.DataFrame:
    """Load matches for a given competition and season ID."""
    return pd.DataFrame(_read_json(f"matches/{competition_id}/{season_id}.json"))

# Load lineups for a given match ID
def load_lineups(match_id: int) -> list:
    """Load team lineups JSON for a given match ID."""
    return _read_json(f"lineups/{match_id}.json")

# Load events for a given match ID, optionally as a pandas DataFrame
def load_events(match_id: int, as_dataframe: bool = False):
    """Load StatsBomb events as a raw list or a flattened pandas DataFrame."""
    raw_events = _read_json(f"events/{match_id}.json")
    if as_dataframe:
        return pd.json_normalize(raw_events, sep="_")
    return raw_events