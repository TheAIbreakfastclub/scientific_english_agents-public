# Zero-cost evidence validation

No paid LLM calls are required. Crossref and PubMed use public endpoints; OpenAlex is optional and may require a free API key and quota. Never enable paid usage. Run locally with Python 3.

Live smoke tests (opt-in):
- python src/shared/evidence.py crossref 10.1038/171737a0
- python src/shared/evidence.py pubmed 13054692
- python src/shared/evidence.py openalex 10.1038/171737a0

Expected: matched metadata, claim_support unverified. Record actual results and date; unavailable is not a fabricated reference.

For claim assessment, use a legally accessible source passage. Record the exact claim, source identifier, passage, study population, design, outcome, and human judgment (supports / partially supports / contradicts / insufficient). Never infer support from title or metadata alone.

Behavioral benchmark: use existing Claude/Mistral access only if included in an existing entitlement or free allocation; otherwise perform manual teacher evaluation. No paid API keys required. See writing-evidence-benchmark.md. Do not equate manual review with model benchmark.

The public repository currently has no HTML or Streamlit interface in its main tree. Integration requires identifying the separate pilot deployment repository. Do not publish a new site as a substitute.
