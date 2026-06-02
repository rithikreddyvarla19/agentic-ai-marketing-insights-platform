from app.tools.anomaly_detection import detect_anomalies
from app.tools.kpi_calculator import CampaignKpis
from app.tools.recommendation import recommend_budget_action


def test_budget_recommendation_for_high_conversion_campaign():
    kpis = CampaignKpis(
        impressions=1000,
        clicks=150,
        conversions=20,
        spend=500.0,
        crm_leads=15,
        ctr=0.15,
        conversion_rate=0.1333,
        cost_per_conversion=25.0,
    )
    anomalies = detect_anomalies(kpis)
    assert anomalies == []
    assert "Increase budget" in recommend_budget_action(kpis, anomalies)
