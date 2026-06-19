# Security policy

This repository must never contain credentials.

Never commit:

- `.env`
- `.venv`
- API keys
- provider credentials
- raw provider logs
- private reviewer notes
- non-public datasets

Run this before every commit:

```bash
make validate
```

If a key is accidentally committed, revoke it immediately and rewrite repository history before pushing.
