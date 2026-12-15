# football-kit

Modular data loaders and spatial coordinate standardization utilities (`105 × 68 m`) for multi-provider football datasets (StatsBomb, Metrica Sports, Wyscout).

## Interactive Pitch Coordinate Explorer

[![Interactive 105 × 68 m Pitch Coordinate Explorer Preview](docs/assets/pitch-explorer-preview.png)](https://steffij-labs.github.io/football_kit/)

- **[Launch Interactive 105 × 68 m Pitch Explorer](https://steffij-labs.github.io/football_kit/)**S
# football-kit

[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![Packaging: src-layout](https://img.shields.io/badge/packaging-src--layout-informational.svg)](https://packaging.python.org/)
[![Tests: pytest](https://img.shields.io/badge/tests-pytest%20passing-brightgreen.svg)](#automated-testing)
[![Live Demo](https://img.shields.io/badge/GitHub%20Pages-Pitch%20Explorer-success.svg)](https://steffij-labs.github.io/football_kit/)

**Modular Data Engineering toolkit for multi-provider football analytics.**  
`football-kit` provides unified data loaders, environment-driven storage management, and vectorized spatial standardization (`105 × 68 m` FIFA standard pitch) across heterogeneous event and tracking data providers (**StatsBomb**, **Metrica Sports**, and **Wyscout**).

---

## Overview & Engineering Goals

In professional football analytics, integrating data from multiple vendors introduces recurring engineering bottlenecks: incompatible pitch coordinate systems, nested raw file hierarchies, and hardcoded local file paths that break reproducibility across machines.

`football-kit` addresses these challenges through four core design principles:
1. **Data–Code Decoupling:** Heavy raw datasets (JSON/CSV) reside in a centralized, OS-agnostic directory configured via `.env`, keeping the Git repository lightweight and portable.
2. **Adapter Pattern for Multi-Provider Ingestion:** Dedicated loader modules abstract provider-specific formats (nested JSON events, 25 Hz positional tracking CSVs) into consistent Python structures and `pandas` DataFrames.
3. **Unified Spatial Reference Frame:** Vectorized transformations map native provider coordinates into a single metric pitch (`105.0 × 68.0 m`) or center-origin Cartesian coordinates (`[-52.5, 52.5] × [-34.0, 34.0] m`).
4. **Reproducibility & Verification:** Structured as an installable `src`-layout package with `pyproject.toml` and verified by automated `pytest` unit tests.

---

## Interactive Pitch Coordinate Explorer

To make spatial transformations immediately verifiable without running local code, the repository includes a standalone browser-based coordinate explorer deployed via GitHub Pages:

[![Interactive 105 × 68 m Pitch Coordinate Explorer Preview](docs/assets/pitch-explorer-preview.png)](https://steffij-labs.github.io/football_kit/)

- **[Launch Live Interactive 105 × 68 m Pitch Explorer](https://steffij-labs.github.io/football_kit/)** — Inspect real-time conversions between standard meters (`105 × 68 m`), StatsBomb (`120 × 80 yd`), Wyscout (`100 × 100 %`), Metrica Sports (`0..1 × 0..1`), and center-origin coordinates.

---

## Repository Architecture

```text
football_kit/
├── pyproject.toml                       # Package metadata, build system, and dependencies
├── README.md                            # Project documentation and architectural roadmap
├── .env.example                         # Public template for local dataset path configuration
├── .gitignore                           # Excludes local .env, cache, and build artifacts
├── docs/                                # GitHub Pages interactive visualization
│   ├── index.html                       # Zero-dependency HTML5 Canvas pitch explorer
│   └── assets/
│       └── pitch-explorer-preview.png   # Static preview for repository documentation
├── src/
│   └── football_kit/                    # Installable source package (src-layout)
│       ├── __init__.py                  # Public API entry point
│       ├── config.py                    # Environment-based path resolution (.env)
│       ├── statsbomb.py                 # StatsBomb Open Data loaders (JSON & DataFrame)
│       ├── metrica.py                   # Metrica Sports event & 25 Hz tracking loaders
│       ├── wyscout.py                   # Wyscout Open Data event & match loaders
│       └── coordinates.py               # Vectorized spatial standardization (105 × 68 m)
└── tests/
    └── test_coordinates.py              # Automated pytest suite for spatial transformations
```

---

## Installation & Environment Setup

### 1. Configure Local Dataset Storage
Datasets are stored outside the repository in a centralized directory (e.g., `~/football_datasets/{statsbomb,metrica,wyscout}`). Copy the example environment file and set your local root path:

```bash
cp .env.example .env
```

Edit `.env` with your local path:
```env
FOOTBALL_DATA_DIR=/path/to/your/football_datasets
```

### 2. Install the Package in Editable Mode
Inside your Conda or virtual environment, install dependencies and link `football-kit` in editable mode so local updates take effect immediately:

```bash
conda install -c conda-forge pandas python-dotenv setuptools pytest -y
pip install --no-deps --no-build-isolation -e .
```

---

## Quickstart Usage

### Loading Multi-Provider Datasets
```python
import football_kit as fk

# Load StatsBomb events as a flattened pandas DataFrame
sb_events = fk.load_statsbomb_events(match_id=7576, as_dataframe=True)

# Load Metrica Sports 25 Hz tracking data and event logs
metrica_events = fk.load_metrica_events(game_id=1)
metrica_home_tracking = fk.load_metrica_tracking(game_id=1, team="Home")

# Load Wyscout Open Data events
wyscout_events = fk.load_wyscout_events(competition="Italy")
```

### Standardizing Spatial Coordinates to Meters (`105 × 68 m`)
```python
import football_kit as fk

# Convert pitch center across different providers -> all return (52.5, 34.0)
sb_center = fk.to_standard_meters(60.0, 40.0, provider="statsbomb")
wy_center = fk.to_standard_meters(50.0, 50.0, provider="wyscout")
mt_center = fk.to_standard_meters(0.5, 0.5, provider="metrica")

# Shift top-left origin [0..105, 0..68] to center-origin [-52.5..52.5, -34..34]
cartesian_center = fk.to_center_origin(*sb_center)  # (0.0, 0.0)

# Standardize DataFrame coordinate columns in-place or as a copy
sb_events_meters = fk.standardize_dataframe_coordinates(
    sb_events, provider="statsbomb", x_col="x", y_col="y", clip=True
)
```

---

## Automated Testing

Run the full `pytest` suite from the repository root to verify scalar, NumPy array, and `pandas` DataFrame coordinate transformations:

```bash
pytest -v
```

---

## Roadmap & Future Developments

The package serves as the core data-engineering foundation for ongoing academic research (Bachelor's Thesis in Business Information Technology — Data Engineering & AI) and applied football analytics workflows:

| Phase | Module / Feature | Technical Scope |
| :--- | :--- | :--- |
| **Phase 1 (Completed)** | Core Ingestion & Spatial Standardization | `src`-layout package, `.env` path management, StatsBomb/Metrica/Wyscout loaders, `105 × 68 m` coordinate engine, `pytest` suite, and GitHub Pages explorer. |
| **Phase 2 (In Progress)** | Tactical Phase Classification (`tactical_phases.py`) | Rule-based and event-sequence segmentation implementing the **14 tactical situations** framework (Coverciano methodology / F. Lorenzon) for context-aware match analysis. |
| **Phase 3 (Planned)** | Passing Networks & Graph Metrics (`networks.py`) | Integration with passing network pipelines (starting-XI cutoff, spatial centroids, bidirectional adjacency matrices, and VAEP-weighted edge valuation). |
| **Phase 4 (Planned)** | Spatial Pitch Control & Threat Models (`spatial_models.py`) | Delaunay triangulation, Voronoi pitch tessellations, Expected Threat (`xT`) grids, and physical Pitch Control surfaces built on center-origin meter coordinates. |
| **Phase 5 (Planned)** | Relational Database ETL & CI/CD | Automated ingestion pipelines into normalized PostgreSQL schemas, expanded unit test coverage (`test_config.py`, `test_loaders.py`), and GitHub Actions workflows. |