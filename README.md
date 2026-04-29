# checkmate-utils

Tiny Python utilities used as a **demo target** for HoarePrompt-style automated PR review at <https://hoare.bjjwwangs.win/pr.html>.

The pull requests opened against this repo are deliberately curated (some correct, some subtly buggy) to showcase a structural code-review pipeline that walks each diff sentence-by-sentence and judges it against the PR description.

## Modules

| Module | What's in it |
|---|---|
| `checkmate_utils/strings.py` | Tiny string helpers |
| `checkmate_utils/stats.py`   | Tiny numeric/array helpers |
| `checkmate_utils/safe_math.py` | "Safe" arithmetic that doesn't blow up on edge inputs |

## Tests

```
pip install pytest
pytest
```

## License

MIT.
