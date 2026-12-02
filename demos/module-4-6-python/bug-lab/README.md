# Module 4–6 bug-fix challenge

This optional challenge contains a deliberately failing API authentication test. The normal `tests/` suite remains the starter baseline; run this separate test only when the instructor reaches the bug-fix stretch goal.

From `demos/module-4-6-python/`, run:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s bug-lab -v
```

Use the `security-auditor` custom agent to investigate without editing, then switch to `python-implementer` to make a reviewed fix and add a permanent regression test to the regular suite. Keep the API bound to loopback and use fixture data only.
