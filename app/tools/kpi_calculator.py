from dataclasses import dataclass


@dataclass(frozen=True)
class CampaignKpis:
    impressions: int
    clicks: int
    conversions: int
    spend: float
    crm_leads: int
    ctr: float
    conversion_rate: float
    cost_per_conversion: float


def calculate_kpis(rows: list) -> CampaignKpis:
    impressions = sum(row.impressions for row in rows)
    clicks = sum(row.clicks for row in rows)
    conversions = sum(row.conversions for row in rows)
    spend = round(sum(row.spend for row in rows), 2)
    crm_leads = sum(row.crm_leads for row in rows)
    ctr = round(clicks / impressions, 4) if impressions else 0.0
    conversion_rate = round(conversions / clicks, 4) if clicks else 0.0
    cost_per_conversion = round(spend / conversions, 2) if conversions else 0.0
    return CampaignKpis(
        impressions=impressions,
        clicks=clicks,
        conversions=conversions,
        spend=spend,
        crm_leads=crm_leads,
        ctr=ctr,
        conversion_rate=conversion_rate,
        cost_per_conversion=cost_per_conversion,
    )
