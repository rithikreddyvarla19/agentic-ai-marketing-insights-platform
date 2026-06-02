def detect_anomalies(kpis) -> list[str]:
    anomalies: list[str] = []
    if kpis.impressions and kpis.ctr < 0.01:
        anomalies.append("CTR is below the 1% monitoring threshold.")
    if kpis.clicks and kpis.conversion_rate < 0.03:
        anomalies.append("Conversion rate is below the 3% monitoring threshold.")
    if kpis.cost_per_conversion > 150:
        anomalies.append("Cost per conversion is above the $150 guardrail.")
    return anomalies
