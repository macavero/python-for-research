# Python for Research
### From scripts to reproducible neuroscience

A hands-on workshop for research associates and scientists who already know Python basics. This is independent teaching material using public Allen Institute datasets, not an official Allen Institute course.

**Five 90-minute sessions | 12 coding challenges | 24 challenge tests | 4 setup checks | 1 Git exercise**

You will work in **Visual Studio Code (VS Code)**, run Python notebooks inside the editor, write reusable Python functions, test them locally, and use your own GitHub fork to practice collaboration.

## Learning path

| Session | Focus | Real public data | Deliverable |
|---|---|---|---|
| 01 | Conda, Git, GitHub, automated testing | All four teaching datasets | Environment configured, first commit and PR |
| 02 | NWB, NumPy, physical units | Cell Types Database, one current-clamp sweep | Current/voltage figure and threshold crossings |
| 03 | pandas, QC, groupby | Visual Behavior Neuropixels, one session's units | Regional mean firing-rate plot |
| 04 | RGB arrays, Gaussian filter, threshold | Mouse Brain Connectivity Atlas section image | Channel/filter/mask comparison |
| 05 | Marker expression, correlation, review | ABC Atlas developing mouse visual cortex, five genes | Expression plots and final pull request |

## Before class: fork, clone and set up VS Code

### 1. Install the tools

Follow organizational IT requirements. You will need Git, an approved Conda distribution (Anaconda or Miniforge), VS Code, and a GitHub account to push your work.

In VS Code, install the **Python** and **Jupyter** extensions published by Microsoft. The latter only allows VS Code to run `.ipynb` files; you will not install or launch JupyterLab. VS Code also offers to install the recommended extensions when you open this repository.

### 2. Fork the instructor's repository on GitHub

Open the workshop repository URL provided by your instructor. Click **Fork**, choose your own GitHub account, and keep the name `python-for-research`. A fork is your own remote repository; you have write access to it. Do not clone the instructor's repository directly if you intend to push your changes.

On **your fork**, select **Code → HTTPS** and copy the URL. In a terminal, replace `YOUR-USERNAME` with your GitHub username:

```bash
git clone https://github.com/YOUR-USERNAME/python-for-research.git
cd python-for-research
git remote -v
code .
```

If `code .` is unavailable, use VS Code's **File → Open Folder** and select the cloned folder.

Check that `origin` is your fork, not the instructor's repository. See [GIT_WORKFLOW.md](GIT_WORKFLOW.md) for a complete step-by-step guide, including branches, pushes, pull requests, and authentication.

### 3. Create and activate your Conda environment

Open **Terminal → New Terminal** inside VS Code, or use Anaconda Prompt if your integrated terminal does not yet recognize Conda. Run these commands from the repository root, where `environment.yml` lives:

```bash
conda env create -f environment.yml
conda activate python-for-research
python -m pip install -e . --no-deps
python -m pytest -m smoke -v
```

- Conda creates an isolated Python environment and installs the dependencies listed in the project files.
- The editable install makes the local `research_workshop` package importable, while allowing you to edit its source code.
- The four smoke tests check that the environment can open all four datasets.

This initial installation needs internet access. All core analysis and tests use bundled files afterward. If your environment already exists, activate it rather than recreating it; use `conda env update -f environment.yml` if dependencies have changed.

### 4. Select the interpreter and notebook kernel

In VS Code, open the command palette (**Ctrl+Shift+P** on Windows/Linux, **Cmd+Shift+P** on macOS), run **Python: Select Interpreter**, and select `python-for-research`.

Open `notebooks/01_environment_and_git.ipynb`. Click **Select Kernel** in the notebook toolbar, choose **Python Environments**, and choose the same Conda environment. Run the first code cell. Verify that the printed interpreter path belongs to that environment.

**No JupyterLab server is needed.** The Conda environment includes `ipykernel` to execute the notebook inside VS Code. For each new class, activate the existing environment and open the next notebook.

## How the challenges work

1. Open the lesson notebook. Read the explanations and run the demonstration cells.
2. Open the specified Python module in `src/research_workshop/`.
3. Replace the `raise NotImplementedError` placeholder with your own implementation. Keep the function name, arguments and specified return behavior. Save your edits.
4. Run tests in the **VS Code integrated terminal**, from the repository root:

```bash
python -m pytest tests/test_ephys.py -v
python -m pytest tests/test_neuropixels.py -v
python -m pytest tests/test_imaging.py -v
python -m pytest tests/test_transcriptomics.py -v
```

To check only one challenge, run e.g. `python -m pytest tests/test_ephys.py -k E1 -v`. You can also open VS Code's **Testing** sidebar, refresh discovery and run individual tests. Read the failures, revise the functions and repeat. Do not change the tests or hard-code their expected values.

At the beginning, **four smoke tests should pass; all 24 challenge tests are expected to fail**. Each challenge module has six tests, two per challenge. After completing the workshop, all 28 should pass.

```bash
python -m pytest -v
```

Return to the notebook after your tests pass. Restart the VS Code notebook kernel and rerun its cells in order to load the latest saved functions. The tests use small synthetic fixtures to check logic, while the notebook analyses use the real public data. Passing tests does not establish scientific validity.

## Git workflow after each session

The complete instructions are in [GIT_WORKFLOW.md](GIT_WORKFLOW.md). You will create a new branch from the updated `main` of **your fork** at the beginning of each session:

| Session | Branch |
|---|---|
| 01 | `workshop/setup` |
| 02 | `workshop/ephys` |
| 03 | `workshop/neuropixels` |
| 04 | `workshop/imaging` |
| 05 | `workshop/transcriptomics` |

Save, test, commit, and push to your fork. Open a pull request with both the base and head repositories set to **your fork**, not the instructor's upstream repository. Review the changes and merge to your own `main` before beginning the next branch.

The included [GitHub Actions workflow](.github/workflows/tests.yml) shows the setup checks and each module's tests separately. Enable workflow execution on your fork if GitHub asks. Incomplete modules are expected to fail; your completed module should turn green. You should not need to modify the workflow.

Public forks and their commit history are public. Use only workshop files and example outputs. Never push internal Allen data, credentials, patient information, private research questions or proprietary scripts. Use a GitHub-provided no-reply commit email if you want to avoid publishing a personal email address.

## Repository structure

```text
python-for-research/
├── notebooks/                 five commented, guided lessons
├── src/research_workshop/     provided readers + challenge stubs
├── tests/                     automated tests and setup checks
├── data/                      compact public-data teaching files
├── scripts/                   Git checker + reproducible data preparation
├── .vscode/                   recommended extensions + test configuration
├── .github/workflows/         GitHub Actions
├── environment.yml
├── requirements.txt
├── GIT_WORKFLOW.md
└── DATA_SOURCES.md
```

## Final deliverable

Produce a reproducible figure using at least one completed function, add a short interpretation and one limitation, cite the original dataset, and open your final pull request on your own fork. Save reproducible analysis code and scientific notes, not unapproved data. See [DATA_SOURCES.md](DATA_SOURCES.md) for source attribution and noncommercial data-use conditions.

If GitHub access is unavailable, clone or unzip the starter, use Git locally, and run the same tests. No GitHub account is required for read-only cloning of a public repository, but an account is needed to fork and push.
