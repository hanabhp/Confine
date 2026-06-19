# GitHub push checklist

Before pushing:

1. Run `make validate`.
2. Confirm there is no `.env` and no `.venv`.
3. Confirm no raw provider API logs are included.
4. Confirm any source dataset under `data/source_public/` is redistributable.
5. Run `make manifest`.
6. Run `make report`.
7. Check `git status --short`.
8. Check `git diff --cached --check` after staging.

Suggested first commit:

```bash
git init
git add .
git diff --cached --check
git commit -m "Initial Failsafe artifact release"
```
