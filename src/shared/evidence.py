"""Read-only bibliographic lookup. Metadata is not evidence of claim support."""
import json
import os
import re
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen
from urllib.error import URLError

def request_json(url):
    req = Request(url, headers={"User-Agent": "SEA-Evidence/1.0", "Accept": "application/json"})
    with urlopen(req, timeout=12) as response:
        return json.load(response)

def normalize_doi(value):
    value = re.sub(r"^https?://(?:dx\.)?doi\.org/|^doi:\s*", "", value.strip(), flags=re.I)
    if not re.fullmatch(r"10\.\d{4,9}/[^\s]+", value):
        raise ValueError("Invalid DOI")
    return value.lower()

def crossref(doi, fetch=request_json):
    doi = normalize_doi(doi)
    url = "https://api.crossref.org/works/" + quote(doi, safe="")
    item = fetch(url)["message"]
    if normalize_doi(item["DOI"]) != doi:
        raise ValueError("DOI mismatch")
    return {"source": "Crossref", "id": doi, "title": item.get("title", [""])[0],
            "url": url, "claim_support": "unverified"}

def openalex(doi, fetch=request_json):
    doi = normalize_doi(doi)
    url = "https://api.openalex.org/works/https://doi.org/" + quote(doi, safe="/")
    key = os.environ.get("OPENALEX_API_KEY")
    if key:
        url += "?" + urlencode({"api_key": key})
    item = fetch(url)
    if normalize_doi(item["doi"]) != doi:
        raise ValueError("DOI mismatch")
    return {"source": "OpenAlex", "id": doi, "title": item.get("display_name", ""),
            "url": url.split("?")[0], "claim_support": "unverified"}

def pubmed(pmid, fetch=request_json):
    if not re.fullmatch(r"[1-9][0-9]{0,11}", str(pmid)):
        raise ValueError("Invalid PMID")
    pmid = str(pmid)
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?" + urlencode(
        {"db": "pubmed", "id": pmid, "retmode": "json"})
    item = fetch(url)["result"][pmid]
    if item.get("error") or str(item.get("uid")) != pmid:
        raise ValueError("PMID not confirmed")
    return {"source": "PubMed", "id": pmid, "title": item.get("title", ""),
            "url": url, "claim_support": "unverified"}

def lookup(provider, identifier, fetch=request_json):
    """Return explicit failure; never treat an unavailable service as a false citation."""
    adapters = {"crossref": crossref, "openalex": openalex, "pubmed": pubmed}
    if provider not in adapters:
        raise ValueError("Unknown provider")
    try:
        return {"metadata_status": "matched", **adapters[provider](identifier, fetch)}
    except (URLError, OSError, ValueError, KeyError, TypeError, IndexError):
        return {"source": provider, "id": identifier, "metadata_status": "unverified",
                "claim_support": "unverified"}

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provider", choices=["crossref", "openalex", "pubmed"])
    parser.add_argument("identifier")
    args = parser.parse_args()
    print(json.dumps(lookup(args.provider, args.identifier), ensure_ascii=False, indent=2))
