# git fetch vs git pull

- `git fetch` downloads remote commits and updates remote-tracking references; it does not integrate them into the current branch.
- `git pull` fetches and then integrates remote changes into the current branch, typically by merge or configured rebase.

```bash
git fetch origin
git pull origin main
```
