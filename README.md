# Team 253 Git Practice

This practice repository follows the Monash Data Fluency Git Tutorial for
FIT3047 Studio 2, Week 5. It was prepared by Team 253 (Git Happens).

The tutorial project is a small Python string calculator (`pycalc`). Its commit
history is intentionally detailed so that studio mentors can inspect the
staging, branching, merging, and conflict-resolution exercises.

## Quick verification

```bash
python -m unittest -v
git log --graph --decorate --oneline --all
```

The current test suite covers addition, subtraction, multiplication, division,
and invalid operators. See [WORKSHOP_RESULTS.md](WORKSHOP_RESULTS.md) for the
chapter-by-chapter results and issues encountered.

The `decimals` branch contains the two commits prepared for the GitHub pull
request exercise.

