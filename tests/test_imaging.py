import numpy as np
import pytest
from research_workshop.imaging import extract_green, smooth, threshold_fraction

# A tiny RGB array makes each channel easy to inspect.
def test_I1_channel():
    rgb=np.array([[[0,9,2],[3,5,5]]])
    np.testing.assert_array_equal(extract_green(rgb), [[9,5]])

# Modifying the extracted channel must not change the original RGB image.
def test_I1_copy():
    x=np.ones((2,2,3)); out=extract_green(x); out[0,0]=0
    assert x[0,0,1] == 1

# A single bright pixel spreads under smoothing; the shape stays the same.
def test_I2_shape_and_smoothing():
    img=np.zeros((9,9));img[4,4]=100
    out=smooth(img,1)
    assert out.shape == img.shape and 0 < out[4,4] < 100
    np.testing.assert_allclose(out.sum(),100)

# Integer image inputs need floating-point output to preserve precision.
def test_I2_float():
    x=np.array([[1,4],[1,4]],dtype=np.uint8)
    result=smooth(x,.8)
    assert np.issubdtype(result.dtype,np.floating)
    assert 1 < result[0,0] < 4

# A 2 x 2 example yields a predictable mask and foreground fraction.
def test_I3_threshold():
    mask, fraction=threshold_fraction(np.array([[0.,1.],[2.,3.]]),2)
    np.testing.assert_array_equal(mask, [[False,False],[True,True]])
    assert mask.dtype==bool and fraction==.5

# Empty input has no meaningful foreground fraction.
def test_I3_empty():
    with pytest.raises(ValueError):threshold_fraction(np.array([]),2)
