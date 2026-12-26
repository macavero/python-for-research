# Data provenance and permitted use

These files use **real public data from the Allen Institute**, not simulated scientific observations. The tiny arrays and tables in `tests/test_*.py` are synthetic unit-test fixtures only. The teaching datasets cover four unrelated experiments/datasets; they must not be joined or treated as matched observations.

Prepared for noncommercial educational use. Data remain subject to original source terms and citation policies. The following citations and URLs must be preserved with the files. For any onward publication or commercial use, check the terms of each original dataset and obtain permission where needed: [Allen Institute Terms of Use](https://alleninstitute.org/legal/terms-of-use), [Citation Policy](https://alleninstitute.org/legal/citation-policy).

| Teaching file | Source | Processing |
|---|---|---|
| `single_cell.nwb` | Allen Institute for Brain Science, Allen Cell Types Database, mouse specimen 464212183, electrophysiology result 464212181, sweep 30, original well-known file 491202878. [Direct original](https://api.brain-map.org/api/v2/well_known_file_download/491202878); [official example](https://allensdk.readthedocs.io/en/v2.16.1/_static/examples/nb/cell_types.html). | Original is legacy NWB. Repackaged as a small NWB 2 teaching derivative using PyNWB, preserving all 804,001 paired voltage/current samples, SI units, 200 kHz sampling rate, source starting time and specimen ID. Other sweeps and metadata omitted. Notebook time is relative to sweep start; output plot decimation is visual only. |
| `neuropixels_units.csv` | Allen Institute for Brain Science, Visual Behavior Neuropixels, session 1044594870. [Original units table](https://visual-behavior-neuropixels-data.s3.us-west-2.amazonaws.com/visual-behavior-neuropixels/project_metadata/units.csv); [official data access](https://allensdk.readthedocs.io/en/v2.16.1/_static/examples/nb/visual_behavior_neuropixels_data_access.html); [metadata fields](https://allensdk.readthedocs.io/en/latest/_static/examples/nb/visual_behavior_neuropixels_dataset_manifest.html). | Selected all units in one session, kept nine relevant columns, sorted by unit_id; no filtering or imputation. These are published spike-sorted unit metrics, **not spike times or raw extracellular traces**. |
| `fluorescence.jpg` | Allen Institute for Brain Science, Allen Mouse Brain Connectivity Atlas, projection experiment 100141599, section image 102146167. [Direct image](https://api.brain-map.org/api/v2/image_download/102146167?range=0,923,0,987,0,4095&downsample=4); [official download documentation](https://community.brain-map.org/t/downloading-an-image/2865). | Original downloaded JPEG unchanged, rendered by provider with display range 0,923,0,987,0,4095 and downsample level 4. The green channel is not a calibrated intensity image; no cell segmentation or absolute fluorescence inference. |
| `gene_expression.csv` | Allen Institute, Allen Brain Cell Atlas, Developing Mouse – Visual Cortex 10X, 20260131 release. [Original example expression CSV](https://allen-brain-cell-atlas.s3.us-west-2.amazonaws.com/metadata/Developing-Mouse-Vis-Cortex-10X/20260131/views/example_gene_expression.csv); [dataset description](https://alleninstitute.github.io/abc_atlas_access/descriptions/Dev-Mouse-Vis-Cortex-10X.html); [official example](https://alleninstitute.github.io/abc_atlas_access/notebooks/dev_mouse_vis_cortex_10X_scRNASeq.html). Dataset listed as CC BY-NC 4.0. | Selected 3,000 authentic rows using pandas sample with random_state=42, sorted by cell_label; all five provided genes (Prox1, Neurod1, Cux2, Fezf2, Olig2). Values are already log2(CPM + 1). No re-normalization, no cell-class assignment, no metadata join. |

Data retrieved 2026-12-25; underlying datasets retain their original release dates and attribution. See `data/manifest.json` for original URLs and checksums of the source downloads and packaged derivatives. For a formal publication consult the source sites and cite their primary publications when applicable.

## Recreate the teaching data

The packaged extracts already allow offline lesson use after dependency installation. To regenerate them, run:

```bash
python scripts/prepare_data.py
```

The script downloads about 225 MB of originals into the ignored `.data-cache` directory. It writes all teaching files under `data/` and updates their checksums. Original data services and downloads can change; do not overwrite the bundled copy until you have made a backup. NWB file hashes may vary on regeneration because file creation metadata may differ. If metadata releases are updated, the contents of an unchanged URL may change.

Do not use these educational subsets to draw biological population-level conclusions. Multiple units or cells are not necessarily multiple independent animals.
