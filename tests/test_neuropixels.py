import numpy as np
import pandas as pd
from research_workshop.neuropixels import filter_units, summarize_regions, select_region

def units():
    return pd.DataFrame({"structure_acronym":["VISp","VISp","CA1","CA1",None],
                         "quality":["good","noise","good","good","good"],
                         "presence_ratio":[.9,1,.95,np.nan,.95],
                         "isi_violations":[.5,.01,.05,.1,.1],
                         "amplitude_cutoff":[.1,.01,.01,.01,.01],
                         "firing_rate":[10,50,20,np.nan,7]}, index=[1,2,3,4,5])

# Check that all quality criteria are applied together.
def test_N1_quality():
    assert filter_units(units()).index.tolist() == [1,3,5]

# Check that callers can change the threshold.
def test_N1_custom_threshold():
    assert filter_units(units(), min_presence=.95).index.tolist() == [3,5]

# Check the per-region count, mean, and ordering.
def test_N2_group_summary():
    out = summarize_regions(units())
    assert out.index.tolist() == ["CA1","VISp"]
    assert out.columns.tolist() == ["n_units","mean_firing_rate"]
    np.testing.assert_allclose(out.n_units, [1,2])
    np.testing.assert_allclose(out.mean_firing_rate, [20,30])

# An empty input should still return the specified table schema.
def test_N2_empty():
    out = summarize_regions(units().iloc[:0])
    assert out.empty and out.columns.tolist() == ["n_units","mean_firing_rate"]

# Filter by exact region and sort highest firing rate first.
def test_N3_sorted():
    assert select_region(units(),"VISp").index.tolist() == [2,1]

# A region absent from the table returns no rows.
def test_N3_missing_region():
    assert select_region(units(),"V1").empty
