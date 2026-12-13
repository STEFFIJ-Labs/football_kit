# load all public functions from the submodules
from .config import get_data_dir, get_provider_dir
from .statsbomb import (
    load_competitions as load_statsbomb_competitions,
    load_matches as load_statsbomb_matches,
    load_lineups as load_statsbomb_lineups,
    load_events as load_statsbomb_events,
)
# load all public functions from the submodules
from .metrica import load_metrica_events, load_metrica_tracking
from .wyscout import load_wyscout_events, load_wyscout_matches

# Define the public API for the package
__all__ = [
    "get_data_dir",
    "get_provider_dir",
    "load_statsbomb_competitions",
    "load_statsbomb_matches",
    "load_statsbomb_lineups",
    "load_statsbomb_events",
    "load_metrica_events",
    "load_metrica_tracking",
    "load_wyscout_events",
    "load_wyscout_matches",
]