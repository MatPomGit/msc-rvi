# ICAISC revision v1.5.0 | E2-E4 evidence
Issue #159. Exploratory offline reanalysis of immutable R05/R06; no new policy runs. The independent enumeration uses the already archived separate geometry implementation. All original evidence is retained.
- [E2 prefix diagnostics](e2/summary.json), [case labels](e2/cases.json), [all prefix labels](e2/prefixes.json), [provenance](e2/PROVENANCE.txt): byte-identical regeneration of all three original CI JSON outputs; original manifest preserved.
- [E4 paired metrics](e4/metrics.json), [provenance](e4/PROVENANCE.txt): baseline contrasts, nested case/family aggregates, positive-gain constraints, paired transitions, operation counts, coverage regret and 10,000 family bootstrap replicates.
- [E4b sensitivity](e4b/sensitivity.json), [provenance](e4b/PROVENANCE.txt): paired operation-count contrasts, exact FLF-step cross-tabs, within-budget features, paired first choices, coverage versus regret, and exact weighted inverse-CDF family resampling. The preplanned Monte Carlo results remain unchanged.
The canonical verifier regenerates all three stages, checks manifests and exact result hashes, then checks the manuscript. The one-time write workflows were removed after verified retention. The v1.5.0 manuscript integrates the retained metrics; final scientific review and visual verification remain pending. The bootstrap represents descriptive family-resampling sensitivity, not confirmatory inference.

## Literature and claim verification (2026-12-07)
- Singh et al. (2009), DOI 10.1613/JAIR.2674: primary PDF pp. 714-715, Section 4, Fig. 3 checked; greedy reward and reward-cost choices can be arbitrarily poor in their example.
- Seipp et al. (2016), https://ijcai.org/proceedings/2016/459: Definition 5 checked (improving successors of alive states remain solvable).
- Mizutani et al. (2025), author version https://arxiv.org/html/2407.00251v2: Sections 2-3 checked, Graph Inspection closed walks, DP/ILP.
- Lipovetzky et al. (2016), https://ai.dmi.unibas.ch/research/reading_group/lipovetzky-et-al-icaps2016.pdf: p. 212, Definitions 2-3 and Theorem 5 checked.
- Steinmetz and Hoffmann (2017), https://ijcai.org/proceedings/2017/614: full-text Sections 2-3 and conclusion; online trap learning and resource-constrained cases. Bibliography pp. 4398-4404, DOI 10.24963/ijcai.2017/614.
- Chekuri and Pal (2005), https://doi.org/10.1109/SFCS.2005.9: publisher abstract and bibliographic record; claim limited to budgeted submodular walk approximation.
- ICAPS 2016 competition description: https://icaps16.icaps-conference.org/contests.html. ICAISC 2027 official instructions: https://icaisc.eu/, full papers preferably around 12 pages.

## Reviewer response and claim-to-evidence map (v1.5.0)
Decisions implement the author-approved scope in [Issue #159](https://github.com/MatPomGit/msc-rvi/issues/159). ACCEPT means the requested scientific correction is addressed; PARTIAL means the relevant concern is addressed within the archived exploratory design, with the specified extension deferred. This is the author's revision record, not an independent acceptance review. All results remain exploratory.

| R | Decision | Response in the manuscript and evidence |
|---|---|---|
| 1 | ACCEPT | Methods: FLF on every executed legal prefix; Results: 1728 labels, step distribution, explicit (4,5,1,3) example. [E2](e2/prefixes.json), [E4b](e4b/sensitivity.json). Counterfactual reruns deferred. |
| 2 | ACCEPT | Uniform legal first-action dead-end expectation, case-weighted and budget-specific; separate legal-start denominators. Table 2, [E2 cases](e2/cases.json), [E4](e4/metrics.json). |
| 3 | PARTIAL | Finite distinct-route enumeration bound and nine-candidate implementation limit, discussion of DP/pruning; scaling experiments deferred. Methods, Discussion. |
| 4 | PARTIAL | Distinguish structural and budget infeasibility (66/42/84); matched budgets, 42 scenes nested in eight families; negative control retained. [E2](e2/summary.json), [E4](e4/metrics.json). New geometries/budgets deferred. |
| 5 | PARTIAL | Specify all nine policies, screening, objective and tie-breaking; paired comparisons and mechanism features. [E4](e4/metrics.json), [E4b](e4b/sensitivity.json). New comparator runs deferred. |
| 6 | ACCEPT | Separate unrestricted and strictly positive-gain continuation classes; identify six cases and ten restricted first actions; distinguish stopping from causal attribution. [E2 cases](e2/cases.json), [E4](e4/metrics.json). |
| 7 | ACCEPT | Independent geometry and enumeration compare complete action sets, minima, witnesses and replay; 192 cases and 1728 traces. [analyze.py](analyze.py), [E2](e2/summary.json). |
| 8 | PARTIAL | Explicit operation-count scope, paired contrasts, stratified group sizes, means, medians, quartiles; Fig. 1 and Table 4. [E4](e4/metrics.json), [E4b](e4b/sensitivity.json). Runtime/instrumentation changes deferred. |
| 9 | ACCEPT | Locate losses in paired traces, distinguish same first choice from changed budget-dependent viability; avoid causal attribution to depth alone. Results, Discussion, [E4b](e4b/sensitivity.json). |
| 10 | PARTIAL | State open routes, distinct candidates, known deterministic geometry, planar costs, absence of physical validation; model extensions deferred. Methods, Discussion. |
| 11 | ACCEPT | Define area-weighted coverage regret; all-case and feasibility-stratified results; compare coverage and regret without claiming a different ranking on identical cases. Table 1, [E4](e4/metrics.json), [E4b](e4b/sensitivity.json). |
| 12 | ACCEPT | Scope claims to the archived grid; paired discordances and resampling qualify completion comparisons. Abstract, Results, Discussion, Conclusion. |
| 13 | PARTIAL | 10000 valid family bootstrap draws, exact 6435-vector sensitivity, equal-family and omission checks; no independent-case inference. Table 5, [E4](e4/metrics.json), [E4b](e4b/sensitivity.json). |
| 14 | PARTIAL | Targeted literature on dead-end reasoning and budgeted inspection; source-specific record above. Chekuri and Pal claim limited to verified abstract; broader review deferred. Related Work. |
| 15 | PARTIAL | Frozen input identities and reproducible analysis; permanent hashes, manifests, provenance, canonical verifier. [E2](e2/PROVENANCE.txt), [E4](e4/PROVENANCE.txt), [E4b](e4b/PROVENANCE.txt). External availability handled separately by author. |
| 16 | ACCEPT | Consolidate scope and limitations, remove repetitive editorial qualifications while retaining evidence boundaries. Main text. |
| 17 | ACCEPT | Consistent names GPC/H2/H3, adaptive weighting, FLF and viable continuation. Methods, tables. |
| 18 | ACCEPT | Define cost, Ok predicate, legal prefixes, A0/Af/Af+ and FLF; specify termination at first full coverage. Methods. |
| 19 | ACCEPT | Replace redundant figures with outcome-stratified effort and first-loss-step distributions; Fig. 1, [plot.py](../../../../../manuscripts/MSC-RVI-P01/icaisc/scripts/plot.py). |
| 20 | PARTIAL | Author-approved title retained; abstract explicitly identifies synthetic finite model and exploratory analysis, within 700 characters. |

Final acceptance requires full CI and separate technical/scientific review at the final SHA. No supplementary article or additional policy simulations are required by the accepted revision scope.

## Editorial refinement v1.5.1
The author requested removal of the standalone Reproducibility section and repository-specific digests and archive terminology from the article. The exact R05 SHA-256 and R06 Git blob remain in the retained E2/E4/E4b provenance and canonical verifier. Methods retain Python 3.12.3, the simulation seed 20261125, statistical seed 20261207, all mathematical definitions, geometry, policy and resampling parameters. Redundant narrative and speculative computational directions were shortened; all five numeric tables, the figure, abstract, title, keywords, conclusions and 11 references retain their scientific substance. No source evidence or scientific computations changed.
