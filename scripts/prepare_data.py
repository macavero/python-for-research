"""Recreate the teaching data from the public original sources.

Run from the repository root after activating the environment:
    python scripts/prepare_data.py
Downloads ~225 MB into .data-cache/; does not require Allen credentials.
"""
from email.utils import parsedate_to_datetime
from pathlib import Path
import hashlib
import json
import shutil
import urllib.request

import h5py
import numpy as np
import pandas as pd
from PIL import Image
from hdmf.backends.hdf5.h5_utils import H5DataIO
from pynwb import NWBFile, NWBHDF5IO
from pynwb.icephys import CurrentClampSeries, CurrentClampStimulusSeries
from pynwb.file import Subject

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / ".data-cache"
DATA = ROOT / "data"
SOURCES = {
    "cell_original.nwb": "https://api.brain-map.org/api/v2/well_known_file_download/491202878",
    "units.csv": "https://visual-behavior-neuropixels-data.s3.us-west-2.amazonaws.com/visual-behavior-neuropixels/project_metadata/units.csv",
    "genes.csv": "https://allen-brain-cell-atlas.s3.us-west-2.amazonaws.com/metadata/Developing-Mouse-Vis-Cortex-10X/20260131/views/example_gene_expression.csv",
    "fluorescence.jpg": "https://api.brain-map.org/api/v2/image_download/102146167?range=0,923,0,987,0,4095&downsample=4",
}
SESSION_ID = 1044594870
GENES = ["Prox1", "Neurod1", "Cux2", "Fezf2", "Olig2"]


def download(name):
    CACHE.mkdir(exist_ok=True)
    path = CACHE / name
    if not path.exists():
        temporary = path.with_suffix(path.suffix + ".part")
        print(f"Downloading {name}", flush=True)
        with urllib.request.urlopen(SOURCES[name], timeout=120) as response, temporary.open("wb") as stream:
            shutil.copyfileobj(response, stream)
        temporary.replace(path)
    return path


def decode(value):
    return value.decode() if isinstance(value, bytes) else str(value)


def single_cell():
    # Source file is legacy NWB 1.0; publish a compact NWB 2 teaching derivative.
    # For this particular Allen pipeline version the original arrays already use SI.
    with h5py.File(download("cell_original.nwb"), "r") as source:
        pipeline = [decode(x) for x in source["general/generated_by"][:]]
        if pipeline != ["pipeline", "IVSCC", "version", "1.0"]:
            raise ValueError(f"Unexpected source pipeline: {pipeline}")
        sweep = source["epochs/Sweep_30"]
        current = sweep["stimulus/timeseries/data"][:]
        voltage = sweep["response/timeseries/data"][:]
        rate = float(sweep["response/timeseries/starting_time"].attrs["rate"])
        assert rate == float(sweep["stimulus/timeseries/starting_time"].attrs["rate"])
        start = float(sweep["response/timeseries/starting_time"][()])
        response_gain = float(sweep["response/timeseries/gain"][()])
        stimulus_gain = float(sweep["stimulus/timeseries/gain"][()])
        date = parsedate_to_datetime(decode(source["session_start_time"][()]))
        location = decode(source["general/intracellular_ephys/Electrode 1/location"][()])
        original_identifier = decode(source["identifier"][()])
        species = decode(source["general/subject/species"][()])
    nwb = NWBFile(
        session_description="Teaching derivative of Allen Cell Types Database: current-clamp sweep 30; unmodified stimulus and response samples in SI units.",
        identifier="allen-celltypes-464212183-sweep30-teaching",
        session_start_time=date,
        institution="Allen Institute for Brain Science",
        source_script="scripts/prepare_data.py",
        source_script_file_name="prepare_data.py",
        notes="Original legacy NWB identifier: " + original_identifier + "; original well-known file 491202878. Preserves all samples and original sampling rate and starting time. Other sweeps and most metadata are omitted.",
        subject=Subject(subject_id="464212183", species=species),
    )
    device = nwb.create_device(name="source_recording_device", description="Device referenced by original recording; model not copied into derivative.")
    electrode = nwb.create_icephys_electrode(name="electrode_1", description="Electrode 1 in Allen source file", device=device, location=location)
    nwb.add_acquisition(CurrentClampSeries(name="voltage_response", data=H5DataIO(voltage, compression="gzip"), electrode=electrode, gain=response_gain, starting_time=start, rate=rate, sweep_number=np.uint32(30)))
    nwb.add_stimulus(CurrentClampStimulusSeries(name="current_stimulus", data=H5DataIO(current, compression="gzip"), electrode=electrode, gain=stimulus_gain, starting_time=start, rate=rate, sweep_number=np.uint32(30)))
    with NWBHDF5IO(str(DATA / "single_cell.nwb"), "w") as io:
        io.write(nwb)


def neuropixels():
    columns = ["unit_id", "ecephys_session_id", "structure_acronym", "quality", "firing_rate", "isi_violations", "presence_ratio", "amplitude_cutoff", "waveform_duration"]
    selected = []
    for chunk in pd.read_csv(download("units.csv"), usecols=columns, chunksize=50_000):
        selected.append(chunk.loc[chunk["ecephys_session_id"] == SESSION_ID, columns])
    result = pd.concat(selected, ignore_index=True).sort_values("unit_id")
    if result.empty:
        raise ValueError(f"No units found for session {SESSION_ID}")
    result.to_csv(DATA / "neuropixels_units.csv", index=False)


def fluorescence():
    original = download("fluorescence.jpg")
    with Image.open(original) as im:
        im.verify()
    shutil.copyfile(original, DATA / "fluorescence.jpg")


def transcriptomics():
    columns = ["cell_label", *GENES]
    table = pd.read_csv(download("genes.csv"), usecols=columns)
    subset = table.sample(n=3000, random_state=42).sort_values("cell_label")
    subset[columns].to_csv(DATA / "gene_expression.csv", index=False)


def main():
    DATA.mkdir(exist_ok=True)
    for step in (single_cell, neuropixels, fluorescence, transcriptomics):
        step()
        print(f"Prepared {step.__name__}")
    manifest = {
        "original_sources": SOURCES,
        "original_sha256": {name: hashlib.sha256((CACHE / name).read_bytes()).hexdigest() for name in SOURCES},
        "derived_sha256": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(DATA.iterdir()) if p.suffix in {".nwb", ".csv", ".jpg"}},
        "neuropixels_session_id": SESSION_ID,
        "transcriptomics_random_seed": 42,
        "transcriptomics_cells": 3000,
    }
    (DATA / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")

if __name__ == "__main__":
    main()
