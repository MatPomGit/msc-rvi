# MSC-RVI-P01 | ICAISC
Version **1.5.1** (editorial and layout correction; scientific results from PR #160 unchanged). [Article PDF](MSC-RVI-P01.pdf), [LaTeX source](main.tex).

**When Do Simple Heuristics Suffice? An Exact-Oracle Analysis of Planning Failures in Robotic Visual Inspection**

The main text contains the prefix-level diagnosis, baseline, regret, paired effort and resampling sensitivity. The [revision evidence](../../../research/evidence/p01/icaisc/revision-v1.5.0/README.md) contains the reproducible analysis and immutable receipts. One scientific figure has two panels. The LNCS class and license are retained.

## Build and verification

From this directory, with latexmk, LuaLaTeX, Poppler and Matplotlib installed:

```bash
python3 scripts/plot.py
latexmk -pdflua -interaction=nonstopmode -halt-on-error main.tex
work="$(mktemp -d)"
python3 scripts/verify.py --out "$work/verified" --build
```

The verifier checks original R05/R06, historical v1.4.0 tables at their pinned revision, regenerates E2/E4/E4b, checks all current tables, title and abstract length, and compares a clean PDF build to the committed PDF. No new policy simulations. Prior drafts remain in Git history, not in this active directory.

## ICAISC submission source archive

Generate the non-anonymized LaTeX source ZIP from this directory:

```bash
python3 scripts/package.py --out MSC-RVI-P01-sources.zip
```

The archive contains only `main.tex`, `llncs.cls`, its license and the referenced PDF figure; the bibliography is embedded in the TeX source. It compiles after extraction with `latexmk -pdflua -interaction=nonstopmode -halt-on-error main.tex`. The manuscript PDF is separate. The canonical verification workflow uploads a source ZIP and the matching manuscript PDF after successful checks. Do not upload the repository archive or the internal scientific evidence bundle. The author handles submission-specific PDF preparation and formal forms separately.

The scientific Methods retain the model, simulation design, random seeds, policy definitions and statistical computation. Repository-specific file identities, checksums, archival manifests and verification procedures are documented in the revision evidence rather than the article.
