"""Session 3: Neuropixels unit metadata challenges."""
import pandas as pd

def filter_units(units, min_presence=0.9, max_isi=0.5, max_cutoff=0.1):
    """N1: return a copy of 'good' units meeting presence >=, isi <=, cutoff <=.
    Missing relevant metrics fail the filters. Retain all columns and original row order.
    These are workshop thresholds, not a universal neuroscience recommendation.
    """
    # TODO N1: Combine all quality criteria, including missing-value behavior.
    raise NotImplementedError("N1: Combine quality-control conditions.")

def summarize_regions(units):
    """N2: dataframe indexed by structure_acronym, alphabetically sorted,
    with columns n_units and mean_firing_rate; exclude missing region or firing rate.
    """
    # TODO N2: Exclude missing observations before grouping by region.
    raise NotImplementedError("N2: Summarize firing rates by region.")

def select_region(units, region):
    """N3: return a copy of rows whose structure_acronym matches region exactly,
    sorted by firing_rate descending. Keep rows with missing rates last.
    """
    # TODO N3: Select matching rows, then sort them by firing rate.
    raise NotImplementedError("N3: Select and sort units.")
