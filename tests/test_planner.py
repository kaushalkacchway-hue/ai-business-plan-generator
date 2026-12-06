from planner import generate_plan


def test_demo_plan_has_core_sections(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    plan, mode = generate_plan(
        {"business_name": "Test Co", "industry": "Food", "idea": "Meal kits"},
        [],
    )
    assert "Executive Summary" in plan
    assert "Competitor Analysis" in plan
    assert "Financial Plan" in plan
    assert "Demo mode" in mode
