from finforensic_case_manager.cases import analyze

def test_case_items():
    out = analyze([{"title": "Finding A", "note": "review"}])
    assert out["items"][0]["title"] == "Finding A"

def test_evidence_hashes():
    out = analyze([{"title": "A"}, {"title": "B"}])
    assert len(out["evidence"]) == 2
