"""Session 4: fluorescence image processing challenges."""
import numpy as np
from scipy.ndimage import gaussian_filter

def extract_green(rgb):
    """I1: return a copy of the green channel of an (H,W,3) RGB array."""
    # TODO I1: Identify the RGB channel axis and return an independent array.
    raise NotImplementedError("I1: Extract the green channel.")

def smooth(image, sigma):
    """I2: apply a 2-D Gaussian filter with reflect edges; output float array.
    sigma is in pixels. Do not modify input. sigma must be nonnegative.
    """
    # TODO I2: Check sigma and preserve precision when smoothing.
    raise NotImplementedError("I2: Smooth the image.")

def threshold_fraction(image, threshold):
    """I3: return (boolean mask, fraction of pixels >= threshold).
    Fraction must be between 0 and 1. Raise ValueError on an empty array.
    """
    # TODO I3: Build the boolean mask and summarize its coverage.
    raise NotImplementedError("I3: Calculate a mask and foreground fraction.")
