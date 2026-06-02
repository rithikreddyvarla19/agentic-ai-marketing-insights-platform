from fastapi.testclient import TestClient

from app.main import create_app


def make_client(tmp_path):
    app = create_app(f"sqlite:///{tmp_path / 'marketing-test.db'}")
    return TestClient(app)


def test_health(tmp_path):
    client = make_client(tmp_path)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_ingest_metrics_and_agent_analysis(tmp_path):
    client = make_client(tmp_path)
    payload = {
        "records": [
            {
                "campaign_id": "demo-campaign",
                "channel": "paid_search",
                "segment": "enterprise",
                "event_date": "2026-05-01",
                "impressions": 1000,
                "clicks": 100,
                "conversions": 12,
                "spend": 240.0,
                "crm_leads": 8,
            }
        ]
    }
    assert client.post("/campaigns/ingest", json=payload).json()["inserted"] == 1

    metrics = client.get("/campaigns/demo-campaign/metrics")
    assert metrics.status_code == 200
    assert metrics.json()["cost_per_conversion"] == 20.0

    insight = client.post("/agents/analyze", json={"campaign_id": "demo-campaign"})
    assert insight.status_code == 200
    assert "recommendation" in insight.json()

    insights = client.get("/agents/insights")
    assert len(insights.json()) == 1
