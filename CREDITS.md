# Credits and provenance

SEED-G was requested and scoped by Paweł Potępa (`clickbytes`). The bootstrap was prepared with AI-assisted implementation and independent agent review. Neither that assistance nor a passing software check is scientific peer review.

## Framework material carried into this repository

| Upstream | Material | Revision | Licence |
| --- | --- | --- | --- |
| [clickbytes/research-boilerplate](https://github.com/clickbytes/research-boilerplate) | Record framework, build/generation/CLI tools, templates, framework documentation, tests, hooks and workflow starting points. Instantiated using its naming/example-removal procedure, then adapted for SEED-G. | `6a4b5c47813bae2562486289996d2f348b4a77fe` | CC0-1.0 |

The inherited framework decision D-0001 retains its upstream date; it is not an earlier SEED-G research event. The project-specific scope is recorded in D-0002. The inherited worked example was removed by `init.py` before project records were created.

## Sources cited, not redistributed as full texts

- Richard Feynman, Robert Leighton and Matthew Sands, *The Feynman Lectures on Physics*, official Caltech online edition: oscillator correspondence, transport, field equations and the limits of analogies.
- NIST, *Digital Library of Mathematical Functions*, section 33.22: Coulomb/Schrodinger models and scale conversions.
- Peter J. Mohr, David B. Newell, Barry N. Taylor and Eite Tiesinga, *CODATA recommended values of the fundamental physical constants: 2022*, published 2025, DOI [10.1103/RevModPhys.97.025002](https://doi.org/10.1103/RevModPhys.97.025002).
- BIPM, official SI defining-constants documentation.
- Silviu-Marian Udrescu and Max Tegmark, [AI Feynman](https://arxiv.org/abs/1905.11481), abstract read as a prior-art lead.
- Max Willsey and colleagues, [egg](https://arxiv.org/abs/2004.03082), abstract read as a prior-art lead.
- Official Python, Git, uv, SymPy and JSON Schema documentation for the selected toolchain.

Exact reading levels, locators and limits are in `sources/` and `references.bib`. Short mathematical fixtures are project-authored representations of known relations; source prose and figures have not been copied into a new dataset.

## Linked repositories

SEED and AVED are separate Git submodules with their own history, authorship, licences and scientific status. DESSERT and MATTER are conditional/reference integrations, as described in [docs/SUBMODULES.md](docs/SUBMODULES.md). A parent-repository licence declaration does not relicense upstream work. Keep upstream attribution when adapting any implementation.

Project-authored material and the inherited CC0 framework are covered by [LICENSE](LICENSE). Other third-party material retains its original licence; add a specific attribution/licence entry before importing any such file.
