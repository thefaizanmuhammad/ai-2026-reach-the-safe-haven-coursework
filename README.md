# Reach the Safe Haven

Use Python 3.12 and the standard library. No package installation is needed.
Run these commands in PowerShell from this folder.

```powershell
py -3.12 run.py --list
py -3.12 run.py -a random -g camp -k 1
py -3.12 examples.py
```

The random agent works immediately. The examples initially report that
computeQValue and runValueIteration are unfinished. Run them again as you work.

Use `git diff cc14f39 -- "*.py"` to compare your code with the original starter files.
