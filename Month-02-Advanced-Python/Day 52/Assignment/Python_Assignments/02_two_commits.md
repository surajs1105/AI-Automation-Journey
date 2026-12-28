# Create two separate commits

```bash
git status
git add hello.py
git commit -m "First update to hello.py"

# Make a second distinct edit, then:
git status
git add hello.py
git commit -m "Second update to hello.py"
git log --oneline
```

The log should show two separate commits.
