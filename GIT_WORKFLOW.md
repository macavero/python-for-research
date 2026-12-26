# Git and GitHub workflow: fork → clone → branch → push → pull request

**Goal:** work independently without changing the instructor's original repository.

| Concept | Meaning |
|---|---|
| Git | Tracks versions of files locally. |
| GitHub | Hosts Git repositories online. |
| Fork | A separate GitHub copy owned by you. |
| Clone | Download a local working copy with its Git history. |
| Branch | An independent line of work. |
| Commit | A local snapshot of staged changes, with a message. |
| Push | Upload local commits to a remote branch. |
| Pull request (PR) | Propose and review changes before merging branches. |

## One-time setup

1. Open the instructor's repository. Click **Fork → Create fork** under your account.
2. In your fork, select **Code → HTTPS**, copy its URL, and clone:

```bash
git clone https://github.com/YOUR-USERNAME/python-for-research.git
cd python-for-research
git remote -v
code .
```

Replace `YOUR-USERNAME` with your GitHub username. The `origin` remote must point to your own GitHub account. Optionally keep a read-only reference to the instructor's repository:

```bash
git remote add upstream INSTRUCTOR_REPOSITORY_URL
git remote -v
```

Replace the placeholder with the real HTTPS clone URL. Do not push to `upstream`.

If Git needs your identity, configure it in this repository only:

```bash
git config user.name "Your Name"
git config user.email "YOUR-GITHUB-NOREPLY-EMAIL"
```

Use the no-reply address shown in your GitHub email settings if you want to keep your personal address private. This identifies commits; it does not authenticate pushes. For HTTPS pushes, follow the browser-based sign-in from Git Credential Manager or VS Code, or use an approved SSH setup. Never put passwords or tokens in code, the repository, or a clone URL.

## Repeat for each session

### A. Start your branch

Only continue after your last PR has been merged into your fork's `main`. Save or commit outstanding changes before switching.

```bash
git status
git switch main
git pull --ff-only origin main
git switch -c workshop/ephys
```

Use the branch for your current lesson:

- `workshop/setup`
- `workshop/ephys`
- `workshop/neuropixels`
- `workshop/imaging`
- `workshop/transcriptomics`

Already created a branch? Use `git switch workshop/ephys` instead of `-c`.

### B. Make and test your change

Edit and save the relevant `src/research_workshop/` module in VS Code, then run this lesson's tests:

```bash
python -m pytest tests/test_ephys.py -v
git status
git diff
```

The VS Code Source Control panel shows changed files, diffs and staged changes as a visual alternative to the terminal commands. Stage specific files instead of blindly adding everything.

### C. Commit and push

Example for session 02:

```bash
git add src/research_workshop/ephys.py
git diff --staged
git commit -m "Complete single-cell electrophysiology challenges"
git push -u origin workshop/ephys
```

The `-u` flag connects the local branch to the matching remote branch. On later pushes from the same branch, `git push` is enough.

### D. Open a PR on your own fork

1. Open your fork on GitHub. Use **Compare & pull request**, or **Pull requests → New pull request**.
2. If GitHub offers to compare across forks, check the repository selectors carefully. Set:
   - **Base repository:** YOUR-USERNAME/python-for-research
   - **Base branch:** main
   - **Head repository:** YOUR-USERNAME/python-for-research
   - **Compare branch:** workshop/ephys
3. Give the PR a meaningful title and explain what changed, what you tested, and one scientific limitation.
4. Inspect **Files changed**. Open **Actions** on your fork; enable workflows if prompted. The smoke checks and each lesson's tests appear separately. Red tests for untouched future lessons are expected.
5. Review and merge the PR **into your own main**. If GitHub's settings prevent merging until every future lesson passes, ask the instructor before changing branch rules; for this learning fork, do not require future-session checks.
6. Before starting the next session, return to local `main` and pull the merge as in step A.

Do not submit all workshop exercises as PRs to the instructor's original repository. That repository remains a clean starter for future cohorts.

## Peer review prompts

- What does the change accomplish?
- Are the function inputs, units and output clear?
- Do passing tests cover a meaningful assumption or edge case?
- Are the scientific interpretation and dataset limitations stated?
- Is there any private information in the diff or notebook output?

## Troubleshooting

- **Push rejected / permission denied:** confirm `git remote -v` points to your own fork, and authenticate to your own GitHub account.
- **Wrong branch:** check `git branch --show-current`. Save/commit or stash existing edits before switching.
- **Updates not showing:** save your Python file, restart the VS Code notebook kernel, run the cells again; use `python -m pytest` in the active environment.
- **Accidental upstream PR:** close it without merging; open a new PR targeting your fork.
- **Behind main:** pull your own fork's `main` before creating a new branch.
- **Instructor updates:** discuss syncing with the instructor before bringing upstream changes into an active exercise branch. A fork is not automatically synchronized with upstream.
- **No GitHub access:** still practice branches, commits and tests locally; the instructor can review `git log` and `git show` in VS Code.
