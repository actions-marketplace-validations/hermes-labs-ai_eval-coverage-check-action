# Eval Coverage Check Action

Fail a GitHub Actions job when a planned case is missing or lacks a score in a finalized Inspect AI evaluation. One unsuccessful but scored case still satisfies coverage. Keep any score-based policy as a separate step.

Use a frozen plan prepared independently of the evaluation export. The roster is a JSON array of case IDs and epochs, such as `[{"id":"case-a","epoch":1}]`. The input log is the full Inspect AI JSON export, not a native `.eval` archive. The scorer name has to match the key in the export.

```yaml
name: Check evaluation coverage
on: [push, workflow_dispatch]
permissions:
  contents: read
jobs:
  coverage:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1
        with:
          persist-credentials: false
      - uses: hermes-labs-ai/eval-coverage-check-action@v0.1.0
        with:
          log: evals/run.json
          roster: evals/planned.json
          scorer: match
```

The action supports Linux and macOS runners. It installs the hash-pinned [Eval Coverage Check 0.3.0 wheel](https://pypi.org/project/eval-coverage-check/0.3.0/) in a temporary environment. It requires outbound access to GitHub and PyPI for setup. It needs no model, API key or secrets.

| Result | Job behavior |
| --- | --- |
| Every planned case was scored | The action succeeds. |
| A planned case is missing or unscored, or the run is held | The action fails and writes an aggregate receipt. |
| Invalid or unsupported input | The action fails with an error and no receipt. |

The action prints only the checker's aggregate receipt, which includes counts and input hashes. Its `receipt` output points to the same JSON on the runner when a receipt exists. The action does not upload files. Keep private evaluation data out of public repositories and jobs. Use a trusted workflow and review log or artifact visibility before using real data.

[Eval Coverage Check source, output contract and format details](https://github.com/hermes-labs-ai/eval-coverage-check)
