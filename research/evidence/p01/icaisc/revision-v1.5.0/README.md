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
