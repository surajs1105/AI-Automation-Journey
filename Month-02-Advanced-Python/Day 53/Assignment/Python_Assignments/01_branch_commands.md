# Git Branch Commands
- `git branch`: list local branches; `git branch name` creates one.
- `git switch name`: switch to an existing branch.
- `git merge name`: merge the named branch into the currently checked-out branch.
Example:
```bash
git switch -c feature-calculator
git switch main
git merge feature-calculator
```
