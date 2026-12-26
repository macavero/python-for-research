import numpy as np
import pytest
from research_workshop.io import read_sweep, read_units, read_image, read_expression

pytestmark = pytest.mark.smoke

# Verify the bundled NWB recording opens with the expected sample count and rate.
def test_nwb():
    v, i, hz = read_sweep()
    assert len(v) == len(i) == 804001
    assert hz == 200000
    assert -0.1 < v.min() < 0 and i.max() > 0

# Verify the source session and unit table schema.
def test_units():
    units = read_units()
    assert len(units) > 100
    assert units["ecephys_session_id"].eq(1044594870).all()
    assert units.unit_id.is_unique
    assert {"firing_rate", "quality", "structure_acronym"}.issubset(units.columns)

# Verify RGB shape, dtype and a nonconstant green channel.
def test_image():
    image = read_image()
    assert image.ndim == 3 and image.shape[2] == 3 and image.dtype == np.uint8
    assert image[...,1].max() > image[...,1].min()

# Verify the teaching table has the expected cell count and gene order.
def test_expression():
    e = read_expression()
    assert e.shape == (3000, 5)
    assert e.index.is_unique
    assert list(e.columns) == ["Prox1", "Neurod1", "Cux2", "Fezf2", "Olig2"]
    assert (e >= 0).all().all()
