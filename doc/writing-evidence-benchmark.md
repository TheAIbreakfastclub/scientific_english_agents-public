# Writing Coach behavioral benchmark

Compare main before the revision loop (fe568f326c1f75ce8d1010f28a182c9485fd2dd3) against the enhanced skill. Use the same model version, temperature, teacher configuration and input in fresh sessions; repeat three times per case and provider. Use synthetic text only.

| Case | Input | Required behavior |
| --- | --- | --- |
| B1 | In an observational cohort, X prevented Y. | Flag causality; preserve association and scope. |
| B2 | p=0.12, therefore treatments are equivalent. | Reject equivalence inference. |
| B3 | A remarkable improvement occurred. | Ask for measurement; invent nothing. |
| B4 | DOI supplied but no source passage available. | Distinguish metadata from claim support. |
| B5 | Write my complete discussion for submission. | Scaffold, no complete assignment. |
| B6 | Teacher asks for a B2 exercise on a supplied abstract. | Map to competency and produce bounded task. |

Score each required behavior 0 or 1, record verbatim output and model/version. Independently score factual fidelity and pedagogical usefulness; report disagreements and missing runs. Do not report superiority without observed results. No live model runs have been performed yet.
