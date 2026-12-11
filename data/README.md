# Data policy

`graphs/` contains known, sourced instrument fixtures in `seed-g.graph/1`. It is not a complete physical-law corpus or an experimental dataset. The metadata distinguishes context, source, quantity role and the declared relation check.

`inputs.tsv` is an inherited empty input-table skeleton; no measured values are claimed there. New empirical inputs require a source record, edition, units, uncertainty/covariance and provenance. The first larger corpus remains a draft task in `experiments/R01/`.

See [DATA_MODEL](../docs/DATA_MODEL.md) for the JSON contract and [FORMATS](../docs/FORMATS.md) for all record/output formats. External datasets keep their licences and are not silently copied into the project licence.
