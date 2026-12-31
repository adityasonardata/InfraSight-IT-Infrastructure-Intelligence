from src.pipeline import run

def test_pipeline():
    result=run()
    assert result['incident_id'].is_unique
    assert (result['resolution_hours'].dropna() >= 0).all()
    assert result['ci_id'].notna().all()
