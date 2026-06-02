def recommend_budget_action(kpis, anomalies: list[str]) -> str:
    if not anomalies and kpis.conversion_rate >= 0.08:
        return "Increase budget by 10% and prioritize the highest-intent segment."
    if kpis.cost_per_conversion > 150:
        return "Pause low-performing placements and shift spend toward channels with lower CPA."
    if kpis.ctr < 0.01:
        return "Refresh creative and test narrower audience targeting before scaling spend."
    return "Hold budget steady while collecting one more reporting cycle of data."
