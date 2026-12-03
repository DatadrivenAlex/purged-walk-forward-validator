# Purged Walk Forward Validator

Offline walk-forward splits that purge training labels overlapping the test period and apply a temporal gap.

## What it demonstrates

Expanding chronological folds, label-interval purging, conservative exclusive gap, deterministic output, invalid/overlapping-window rejection.

## How it works

Test windows are half-open `[start, end)`. A training example must start before the test window and have `label_end < test_start - gap`; intervals ending exactly at the cutoff are purged. Timestamps and gap must use the same unit. Test examples are selected by start time.

## Run

Requires Python 3.11 or later; no third-party dependencies. From the repository root:

```sh
python purged_split.py examples/splits.json
python -m unittest discover -s tests -v
```

The JSON input in `examples/` is deliberately small and synthetic. The module can also be imported in other Python code.

## Scope and limitations

Inputs must provide correct feature-start and label-end times in a common integer unit. This is an expanding chronological split with an exclusive pre-test gap, not general combinatorial purged CV. It cannot detect future-derived features, entity leakage, late-arriving labels or invalid timestamps. It trains no model.

This is an educational demonstration, not a production deployment.
