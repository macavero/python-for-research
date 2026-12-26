"""Session 2: single-cell electrophysiology challenges."""
import numpy as np

def time_axis(n_samples, sampling_rate):
    """E1: return n_samples seconds starting at zero; reject negative n or nonpositive rate."""
    # TODO E1: Validate inputs and construct sample times in seconds.
    raise NotImplementedError("E1: Build a time axis from the sampling rate.")

def to_millivolts(voltage_v):
    """E2: return an array of voltage values in mV, without mutating the input."""
    # TODO E2: Convert physical units; keep the input unchanged.
    raise NotImplementedError("E2: Convert V to mV.")

def upward_crossings(voltage_mv, sampling_rate, threshold_mv=0):
    """E3: times (s) of samples transitioning from < threshold to >= threshold.
    A trace starting above threshold is not a crossing. This is a simple demonstration,
    not a production spike detector.
    """
    # TODO E3: Compare adjacent samples and convert crossing indices to time.
    raise NotImplementedError("E3: Detect upward threshold crossings.")
