import numpy as np
import pandas as pd
import pytest
from research_workshop.transcriptomics import select_genes, detection_fraction, gene_correlation

def expression():
    return pd.DataFrame({"A":[0,2,4,np.nan],"B":[4,2,0,8],"C":[0,0,0,0],"D":[np.nan]*4})

# Returned genes should follow the requested column order.
def test_T1_select_order():
    assert select_genes(expression(),["C","A"]).columns.tolist()==["C","A"]

# Unknown gene names should raise KeyError.
def test_T1_unknown_gene():
    with pytest.raises(KeyError):select_genes(expression(),["Z"])

# Divide by nonmissing observations; all-missing genes are undefined.
def test_T2_fraction():
    out=detection_fraction(expression())
    assert out.index.tolist()==["A","B","C","D"]
    np.testing.assert_allclose(out.to_numpy(),[2/3,.75,0,np.nan],equal_nan=True)

# Fully detected expression yields a fraction of one.
def test_T2_all_detected():
    assert detection_fraction(pd.DataFrame({"A":[1,2]}))["A"]==1

# Anti-correlated toy genes have Pearson correlation of -1.
def test_T3_corr():
    c=gene_correlation(expression())
    assert c.index.tolist()==["A","B","C","D"] and c.columns.tolist()==["A","B","C","D"]
    assert c.loc["A","B"] == pytest.approx(-1)

# A constant gene has undefined Pearson correlation.
def test_T3_constant_gene():
    assert np.isnan(gene_correlation(expression()).loc["C","A"])
