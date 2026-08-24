# Workshop results

## 1. Installation and setup

- Verified Git on Windows: `git version 2.53.0.windows.3`.
- Configured repository-local author details to avoid exposing a personal email.
- Configured the tutorial's graphical history alias: `git lsd`.
- Used a plain-text editor workflow and an MIT licence.
- A GitHub remote, public repository, and collaborator invitations will be added
  after account login and team confirmation.

## 2. Git theory

We reviewed repositories, hashes and diffs, commits, tags, branches, merges,
checkouts, and distributed remotes. The key distinction is that the working
copy contains editable files, the staging area selects the next snapshot, and
the repository stores the committed history. A branch is a movable name for a
commit, while a tag is normally a fixed name for a particular commit.

## 3. Working with Git

- Created `calc.py` and used `status`, `diff`, `add`, `commit`, `log`, and
  checkout/switch concepts.
- Built a linear history for addition, invalid input (`None`), and subtraction.
- Created `use-unpacking`, fixed the intentionally introduced string-conversion
  bug, and merged it with documentation changes made on `main`.
- Created independent `add-multiplication` and `add-division` branches.
- Reproduced a content conflict when both branches changed the same part of
  `calc.py`, removed the conflict markers, kept both operators, staged the
  resolution, and completed the merge.
- Replaced the comments with a PEP 257 one-line function docstring.
- Added regression tests. `python -m unittest -v` reports 2 tests passing.

The branch structure can be inspected with:

```bash
git log --graph --decorate --oneline --all
```

## 4. Working with GitHub

- Prepared a `decimals` branch from `main`.
- Commit 1 changes the first operand conversion from `int` to `float`.
- Commit 2 applies the requested review change to the second operand as well.
- The branch is ready to push and use for a pull request after the public remote
  and collaborators are configured.

## 5. Advanced topics

We reviewed the purpose of releases, cherry-picking, squashing commits,
continuous integration, and pull requests against pull requests. These are
discussion topics in the tutorial rather than required implementation steps.

## Issues encountered

1. The normal `python` command opened the Windows Store alias instead of an
   installed interpreter. We located an installed Python runtime and used its
   full path to run the exercises and tests.
2. Git reported CRLF conversion warnings on Windows. These are line-ending
   notices rather than failed commits; the tracked text remained correct.
3. The multiplication and division branches produced the expected merge
   conflict because both inserted code at the same location. We resolved it by
   retaining both operator blocks, removing Git's markers, staging, and
   committing the result.
4. GitHub is not signed in within the current browser session and GitHub CLI is
   not installed, so the public remote and collaboration steps require browser
   login before they can be completed.

