# Merge Conflict Guide
A merge conflict occurs when Git cannot automatically combine changes, often because branches changed the same lines differently.
1. Run `git status` and identify conflicted files.
2. Open each file and review `<<<<<<<`, `=======`, `>>>>>>>` markers.
3. Choose or combine the intended content; remove markers.
4. Save, then run:
```bash
git add <resolved-file>
git commit
```
Review the resolved file before committing.
