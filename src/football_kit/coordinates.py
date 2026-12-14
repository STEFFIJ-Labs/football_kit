from typing import Tuple, Union
import numpy as np
import pandas as pd

CoordType = Union[float, int, np.ndarray, pd.Series]

# Standard pitch dimensions in meters (FIFA / UEFA reference)
STANDARD_PITCH_LENGTH: float = 105.0
STANDARD_PITCH_WIDTH: float = 68.0

# Provider-specific native pitch dimensions
STATSBOMB_LENGTH: float = 120.0
STATSBOMB_WIDTH: float = 80.0

WYSCOUT_LENGTH: float = 100.0
WYSCOUT_WIDTH: float = 100.0

# Metrica Sports uses normalized coordinates in the range [0, 1] for both axes
def _apply_clipping(x: CoordType, y: CoordType) -> Tuple[CoordType, CoordType]:
    """Clamp coordinates within [0, 105] x [0, 68] meter pitch boundaries."""
    x_clipped = np.clip(x, 0.0, STANDARD_PITCH_LENGTH)
    y_clipped = np.clip(y, 0.0, STANDARD_PITCH_WIDTH)
    return x_clipped, y_clipped

# Convert coordinates from different providers to standard meters
def statsbomb_to_meters(
    x: CoordType, y: CoordType, clip: bool = False
) -> Tuple[CoordType, CoordType]:
    """Convert StatsBomb coordinates (120 x 80 yards) to meters (105 x 68)."""
    x_m = x * (STANDARD_PITCH_LENGTH / STATSBOMB_LENGTH)
    y_m = y * (STANDARD_PITCH_WIDTH / STATSBOMB_WIDTH)
    if clip:
        return _apply_clipping(x_m, y_m)
    return x_m, y_m

# Convert Wyscout percentage coordinates to standard meters
def wyscout_to_meters(
    x: CoordType, y: CoordType, clip: bool = False
) -> Tuple[CoordType, CoordType]:
    """Convert Wyscout percentage coordinates (100 x 100) to meters (105 x 68)."""
    x_m = x * (STANDARD_PITCH_LENGTH / WYSCOUT_LENGTH)
    y_m = y * (STANDARD_PITCH_WIDTH / WYSCOUT_WIDTH)
    if clip:
        return _apply_clipping(x_m, y_m)
    return x_m, y_m

# Convert Metrica Sports normalized coordinates to standard meters
def metrica_to_meters(
    x: CoordType, y: CoordType, clip: bool = False
) -> Tuple[CoordType, CoordType]:
    """Convert Metrica Sports normalized coordinates (0..1 x 0..1) to meters (105 x 68)."""
    x_m = x * STANDARD_PITCH_LENGTH
    y_m = y * STANDARD_PITCH_WIDTH
    if clip:
        return _apply_clipping(x_m, y_m)
    return x_m, y_m

# Convert coordinates from any provider to standard meters
def to_standard_meters(
    x: CoordType, y: CoordType, provider: str, clip: bool = False
) -> Tuple[CoordType, CoordType]:
    """Dispatch coordinate conversion to standard meters based on provider name."""
    normalized_provider = provider.lower().strip()
    # Dispatch to the appropriate conversion function based on the provider
    if normalized_provider == "statsbomb":
        return statsbomb_to_meters(x, y, clip=clip)
    if normalized_provider == "wyscout":
        return wyscout_to_meters(x, y, clip=clip)
    if normalized_provider == "metrica":
        return metrica_to_meters(x, y, clip=clip)

    raise ValueError(
        f"Unsupported provider '{provider}'. Expected 'statsbomb', 'wyscout', or 'metrica'."
    )

# Standardize DataFrame coordinates to meters
def standardize_dataframe_coordinates(
    df: pd.DataFrame,
    provider: str,
    x_col: str = "x",
    y_col: str = "y",
    inplace: bool = False,
    clip: bool = False,
) -> pd.DataFrame:
    """Convert x and y columns of a DataFrame into standard meters (105 x 68)."""
    if x_col not in df.columns or y_col not in df.columns:
        raise KeyError(f"Columns '{x_col}' and '{y_col}' must exist in the DataFrame.")

    target_df = df if inplace else df.copy()
    target_df[x_col], target_df[y_col] = to_standard_meters(
        target_df[x_col], target_df[y_col], provider=provider, clip=clip
    )
    return target_df


def to_center_origin(x: CoordType, y: CoordType) -> Tuple[CoordType, CoordType]:
    """Shift top-left meter coordinates [0..105, 0..68] to center-origin [-52.5..52.5, -34..34]."""
    x_centered = x - (STANDARD_PITCH_LENGTH / 2.0)
    y_centered = (STANDARD_PITCH_WIDTH / 2.0) - y
    return x_centered, y_centered