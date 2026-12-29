# Git Branching Practice
```bash
git branch
git switch -c feature-addition
git status
git add addition.py
git commit -m "Added addition feature"
git switch main
git merge feature-addition
git log --oneline --all --graph
```
`git branch` lists/creates branches; `git switch` changes branches; `git merge` integrates another branch into the current branch.
