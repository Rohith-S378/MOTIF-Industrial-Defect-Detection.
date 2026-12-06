# Data and model policy

## Raw data

The repository is not a raw-dataset mirror.

Do not commit:

- CSDD images or labels.
- NEU-DET images or XML annotations.
- THERNESS FLAC, AVI, JPG, CSV, or feature caches.
- Kaggle caches.
- Hugging Face credentials.
- Private dataset export URLs.

## Licensed or permission-limited data

- CSDD: no explicit dataset license was supplied.
- NEU-DET: research-use permission is recorded.
- THERNESS: license and terms must be checked on the Hugging Face dataset page.

Data cards must reflect actual permission rather than assume open licensing.

## Small artifacts

The repository may contain:

- Data YAML files.
- Split manifests.
- Metrics.
- Confusion matrices.
- Small representative plots.
- Public source links.
- Dataset-card descriptions.

## Model checkpoints

Checkpoints should be shared only if:

- Dataset terms allow redistribution.
- The model contains no prohibited private media.
- GitHub or Git LFS size limits are respected.
- Checkpoint provenance is documented.

The repository should provide external-download instructions whenever a
checkpoint cannot be committed.
