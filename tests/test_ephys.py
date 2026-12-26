import numpy as np
import pytest
from research_workshop.ephys import time_axis, to_millivolts, upward_crossings

# Four samples at 1 kHz are separated by 1 ms.
def test_E1_shape_and_time():
    np.testing.assert_allclose(time_axis(4, 1000), [0, .001, .002, .003])

# Invalid sampling rates should fail explicitly.
def test_E1_invalid_rate():
    with pytest.raises(ValueError):
        time_axis(5, 0)

# Known inputs make the V-to-mV conversion easy to verify.
def test_E2_units():
    np.testing.assert_allclose(to_millivolts([-0.065, 0.025]), [-65, 25])

# A function should not change the caller's original array.
def test_E2_no_mutation():
    x = np.array([-.07, .01]); to_millivolts(x)
    np.testing.assert_allclose(x, [-.07, .01])

# The second sample in each upward crossing defines its time.
def test_E3_crossings():
    np.testing.assert_allclose(upward_crossings([-1, 0, 2, -3, 4], 1000), [.001, .004])

# A trace that starts above threshold does not contain a crossing.
def test_E3_start_above():
    assert len(upward_crossings([2, 3, 1], 1000)) == 0
