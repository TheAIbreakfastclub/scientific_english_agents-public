import importlib.util
from pathlib import Path
import pytest

spec = importlib.util.spec_from_file_location("evidence", Path(__file__).resolve().parents[1] / "src" / "shared" / "evidence.py")
e = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e)

def test_crossref():
    result = e.lookup("crossref", "10.1234/example", lambda url: {"message": {"DOI": "10.1234/example", "title": ["Example"]}})
    assert result["metadata_status"] == "matched"
    assert result["claim_support"] == "unverified"

def test_mismatch():
    assert e.lookup("crossref", "10.1234/example", lambda url: {"message": {"DOI": "10.1234/other"}})["metadata_status"] == "unverified"

def test_openalex():
    assert e.lookup("openalex", "10.1234/example", lambda url: {"doi": "https://doi.org/10.1234/example", "display_name": "Example"})["metadata_status"] == "matched"

def test_pubmed():
    assert e.lookup("pubmed", "123", lambda url: {"result": {"123": {"uid": "123", "title": "Example"}}})["metadata_status"] == "matched"

def test_invalid_identifier():
    assert e.lookup("pubmed", "private manuscript", lambda url: pytest.fail("Unexpected network call"))["metadata_status"] == "unverified"

def test_unavailable():
    def fail(url):
        raise OSError("offline")
    assert e.lookup("crossref", "10.1234/example", fail)["claim_support"] == "unverified"
