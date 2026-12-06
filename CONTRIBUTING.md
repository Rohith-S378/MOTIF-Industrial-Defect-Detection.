# Contributing

## Documentation claims

Use the status labels in [project status](PROJECT_STATUS.md):

- Completed pilot.
- Incomplete.
- Proposed.
- Blocked.
- Not implemented.

Do not present a proposal or pilot as validated completion.

## Dataset contributions

Do not commit raw datasets or private credentials.

Before documenting a new dataset, record:

- Source URL.
- Acquisition method.
- License or permission status.
- Data version.
- Preprocessing.
- Train/validation/test policy.
- Known limitations.

## Code contributions

- Keep Kaggle-specific paths configurable.
- Use deterministic seeds.
- Add a command and output description.
- Add syntax or schema validation.
- Report environment versions.
- Do not silently alter class mappings or split policies.
- Do not hide excluded data or failed runs.

## Experiment contributions

Every experiment should preserve:

- Configuration.
- Seed.
- Fold or split.
- Training logs.
- Test metrics.
- Checkpoints or external checkpoint location.
- Environment version snapshot.
- Known failures and deviations.
