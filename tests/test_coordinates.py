import numpy as np
import pandas as pd
import pytest

from football_kit.coordinates import (
    STANDARD_PITCH_LENGTH,
    STANDARD_PITCH_WIDTH,
    metrica_to_meters,
    standardize_dataframe_coordinates,
    statsbomb_to_meters,
    to_center_origin,
    to_standard_meters,
    wyscout_to_meters,
)


def test_statsbomb_to_meters_reference_points():
    """Verify StatsBomb yard coordinates (120 x 80) convert to meters (105 x 68)."""
    assert statsbomb_to_meters(0.0, 0.0) == pytest.approx((0.0, 0.0))
    assert statsbomb_to_meters(60.0, 40.0) == pytest.approx((52.5, 34.0))
    assert statsbomb_to_meters(120.0, 80.0) == pytest.approx(
        (STANDARD_PITCH_LENGTH, STANDARD_PITCH_WIDTH)
    )


def test_wyscout_to_meters_reference_points():
    """Verify Wyscout percentage coordinates (100 x 100) convert to meters (105 x 68)."""
    assert wyscout_to_meters(0.0, 0.0) == pytest.approx((0.0, 0.0))
    assert wyscout_to_meters(50.0, 50.0) == pytest.approx((52.5, 34.0))
    assert wyscout_to_meters(100.0, 100.0) == pytest.approx(
        (STANDARD_PITCH_LENGTH, STANDARD_PITCH_WIDTH)
    )


def test_metrica_to_meters_reference_points():
    """Verify Metrica normalized coordinates (0..1 x 0..1) convert to meters (105 x 68)."""
    assert metrica_to_meters(0.0, 0.0) == pytest.approx((0.0, 0.0))
    assert metrica_to_meters(0.5, 0.5) == pytest.approx((52.5, 34.0))
    assert metrica_to_meters(1.0, 1.0) == pytest.approx(
        (STANDARD_PITCH_LENGTH, STANDARD_PITCH_WIDTH)
    )


def test_clipping_out_of_bounds_coordinates():
    """Verify out-of-bounds values are preserved by default and clamped when clip=True."""
    raw_x, raw_y = statsbomb_to_meters(-5.0, 85.0, clip=False)
    assert (raw_x, raw_y) == pytest.approx((-4.375, 72.25))

    clipped_x, clipped_y = statsbomb_to_meters(-5.0, 85.0, clip=True)
    assert (clipped_x, clipped_y) == pytest.approx((0.0, 68.0))


@pytest.mark.parametrize(
    "provider, raw_x, raw_y",
    [
        ("StatsBomb", 60.0, 40.0),
        (" wyscout ", 50.0, 50.0),
        ("METRICA", 0.5, 0.5),
    ],
)
def test_to_standard_meters_provider_dispatch(provider, raw_x, raw_y):
    """Verify unified dispatcher handles case/whitespace and converts pitch center."""
    x_m, y_m = to_standard_meters(raw_x, raw_y, provider=provider)
    assert (x_m, y_m) == pytest.approx((52.5, 34.0))


def test_to_standard_meters_invalid_provider_raises():
    """Verify unsupported provider names raise a clear ValueError."""
    with pytest.raises(ValueError, match="Unsupported provider"):
        to_standard_meters(10.0, 10.0, provider="opta")


def test_vectorized_numpy_array_conversion():
    """Verify NumPy arrays are converted element-wise without loops."""
    x_arr = np.array([0.0, 60.0, 120.0])
    y_arr = np.array([0.0, 40.0, 80.0])

    x_m, y_m = to_standard_meters(x_arr, y_arr, provider="statsbomb")

    np.testing.assert_allclose(x_m, np.array([0.0, 52.5, 105.0]))
    np.testing.assert_allclose(y_m, np.array([0.0, 34.0, 68.0]))


def test_standardize_dataframe_coordinates_copy_and_inplace():
    """Verify DataFrame conversion preserves original by default and mutates when inplace=True."""
    df = pd.DataFrame(
        {
            "pass_end_x": [0.0, 60.0, 120.0],
            "pass_end_y": [0.0, 40.0, 80.0],
        }
    )

    converted = standardize_dataframe_coordinates(
        df, provider="statsbomb", x_col="pass_end_x", y_col="pass_end_y", inplace=False
    )

    # Original DataFrame remains untouched
    assert df["pass_end_x"].tolist() == [0.0, 60.0, 120.0]
    np.testing.assert_allclose(converted["pass_end_x"], [0.0, 52.5, 105.0])
    np.testing.assert_allclose(converted["pass_end_y"], [0.0, 34.0, 68.0])

    # In-place conversion mutates the target DataFrame directly
    standardize_dataframe_coordinates(
        df, provider="statsbomb", x_col="pass_end_x", y_col="pass_end_y", inplace=True
    )
    np.testing.assert_allclose(df["pass_end_x"], [0.0, 52.5, 105.0])


def test_standardize_dataframe_missing_columns_raises():
    """Verify missing coordinate columns raise a KeyError."""
    df = pd.DataFrame({"wrong_x": [10.0], "wrong_y": [20.0]})
    with pytest.raises(KeyError):
        standardize_dataframe_coordinates(df, provider="statsbomb")


def test_to_center_origin_transformation():
    """Verify top-left meter coordinates shift accurately to center-origin pitch."""
    assert to_center_origin(0.0, 0.0) == pytest.approx((-52.5, 34.0))
    assert to_center_origin(52.5, 34.0) == pytest.approx((0.0, 0.0))
    assert to_center_origin(105.0, 68.0) == pytest.approx((52.5, -34.0))