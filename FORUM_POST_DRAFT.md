# Team 253 - Week 5 Studio 2 Git Practice

Hello, we are Team 253 (Git Happens). We completed the Monash Data Fluency Git
Tutorial using the `pycalc` exercise.

**Public GitHub repository:**
https://github.com/lgee0007-lab/team253-git-practice

## Chapter 1 - Installation and setup

We verified Git 2.53.0 on Windows, configured repository-local author details,
added the `git lsd` graphical-history alias, and used a plain-text workflow with
an MIT licence.

## Chapter 2 - Git theory

We reviewed repositories, SHA hashes and diffs, the working copy, staging area,
commits, checkouts, tags, branches, merges, and distributed remotes. We can now
explain how `add` selects a snapshot, `commit` records it, and `push`/`fetch`
synchronise separate repository histories.

## Chapter 3 - Working with Git

We created `calc.py`, built a linear history for addition, invalid input and
subtraction, and then completed the branch exercises. The `use-unpacking`
branch was fixed and merged with documentation changes on `main`. Independent
`add-multiplication` and `add-division` branches produced the expected content
conflict; we manually retained both changes, removed the conflict markers, and
committed the resolution. We also converted the function documentation to a
PEP 257 docstring.

Verification result: 2 unit tests passed, covering all four operators and an
unknown operator. The repository's graph shows both branch-and-merge exercises.

## Chapter 4 - Working with GitHub

We pushed `main` and the prepared `decimals` branch to the public repository.
The `decimals` branch contains one commit allowing the first operand to be a
decimal and a second review-style commit applying the same change to the second
operand.

**Pull request:**
https://github.com/lgee0007-lab/team253-git-practice/pull/1

## Chapter 5 - Advanced topics

We reviewed releases, cherry-picking, squashing, CI, and PRs against PRs.

## Issues encountered

1. On Windows, `python` initially resolved to the Microsoft Store alias. We
   located an installed interpreter and used it to run the tests.
2. Git displayed CRLF line-ending warnings; these did not prevent the commits.
3. The multiplication/division merge conflict required manual resolution. We
   inspected the conflict markers, kept both operator implementations, staged
   the corrected file, and completed the merge.

Full chapter results and the inspectable commit history are in the repository.
