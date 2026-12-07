# MSC-RVI-P01 | ICAISC

Version **1.4.0**. [Article PDF](MSC-RVI-P01.pdf), [LaTeX source](main.tex). The scientific text and existing PDF are retained from [PR #156](https://github.com/MatPomGit/msc-rvi/pull/156). The second figure is defined in LaTeX; the external figure is in `figures/`. The LNCS class and license are included.

## Scientific revision v1.5.0 (in progress)

Author-approved title: **When Do Simple Heuristics Suffice? An Exact-Oracle Analysis of Planning Failures in Robotic Visual Inspection**. The [revision evidence](../../../research/evidence/p01/icaisc/revision-v1.5.0/README.md) contains the completed offline analyses. The manuscript PDF and source above remain v1.4.0 until the revised manuscript and corresponding PDF are validated together.

## Build

From this directory (Fedora with latexmk, LuaLaTeX and Poppler):

```bash
latexmk -pdflua -interaction=nonstopmode -halt-on-error main.tex
```

The local build produces `main.pdf`. The verification command below produces the canonical PDF filename outside the repository. To regenerate the external figure, run `python3 scripts/plot.py` (Matplotlib required).

## Reproduction

The original R05 ZIP is retained in the repository at `research/evidence/p01/icaisc/r05.zip`; its SHA-256 is recorded in the [evidence manifest](../../../research/evidence/p01/icaisc/README.md). The R06 source is pinned by commit in the verifier. From this directory:

```bash
work="$(mktemp -d)"
python3 scripts/verify.py --out "$work/verified" --build
```

The verifier first checks all 25 historical files against the archived SHA-256 manifest. The verifier uses Python 3.11+ and standard library, checks the original archived data, reference aggregates, labels, tables and clean compilation. No new simulations. CI: [icaisc-verify.yml](../../../.github/workflows/icaisc-verify.yml). Historical versions and operational prompts remain available at [the pre-consolidation revision](https://github.com/MatPomGit/msc-rvi/tree/f69de92be9b636e6703735d4c7d77b95beb526f9/manuscripts/MSC-RVI-P01/icaisc).
