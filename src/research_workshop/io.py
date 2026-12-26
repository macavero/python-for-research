"""Provided data readers: learners use, but do not need to edit, these helpers."""
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image
from pynwb import NWBHDF5IO

# Resolve data relative to this source file, not the terminal's current folder.
# This works when running from either the repository root or notebooks/.
DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def read_sweep(path=DATA_DIR / "single_cell.nwb"):
    """Read a teaching NWB2 file; return volts, amperes, and Hz."""
    # Open the NWB file read-only. The context manager closes it automatically.
    with NWBHDF5IO(str(path), "r") as io:
        nwb = io.read()
        v = nwb.acquisition["voltage_response"]
        i = nwb.stimulus["current_stimulus"]

        # Materialize the arrays before closing the file. NWB conversion and
        # offset transform stored values into the physical units in its metadata.
        voltage = np.asarray(v.data[:], dtype=float) * v.conversion + v.offset
        current = np.asarray(i.data[:], dtype=float) * i.conversion + i.offset
        return voltage, current, float(v.rate)


def read_units():
    """Read the public Neuropixels unit-level metadata as a DataFrame."""
    return pd.read_csv(DATA_DIR / "neuropixels_units.csv")


def read_image():
    """Read the fluorescence display JPEG as a height × width × 3 array."""
    with Image.open(DATA_DIR / "fluorescence.jpg") as image:
        return np.asarray(image.convert("RGB"))


def read_expression():
    """Read the expression table with unique cell labels as the row index."""
    return pd.read_csv(DATA_DIR / "gene_expression.csv", index_col="cell_label")
