"""Session 5: single-cell transcriptomic gene-expression challenges."""
import pandas as pd

def select_genes(expression, genes):
    """T1: return a copy of requested gene columns in the requested order.
    Let pandas raise KeyError for a missing gene.
    """
    # TODO T1: Select the requested columns in order, without changing the input.
    raise NotImplementedError("T1: Select marker genes.")

def detection_fraction(expression):
    """T2: per-gene fraction of nonmissing cells with expression > 0.
    Return a Series with the original gene order. All-missing gene -> NaN.
    """
    # TODO T2: Account for missing cells when calculating the fraction.
    raise NotImplementedError("T2: Compute the detected fraction per gene.")

def gene_correlation(expression):
    """T3: Pearson gene-by-gene correlation dataframe, pairwise complete observations.
    Preserve original gene order; constant gene correlations are NaN.
    """
    # TODO T3: Return gene-by-gene Pearson correlations with the input column order.
    raise NotImplementedError("T3: Calculate a correlation matrix.")
