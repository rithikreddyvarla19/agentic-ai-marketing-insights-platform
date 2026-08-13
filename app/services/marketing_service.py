from sqlalchemy.orm import Session

from app.models import CampaignInsight, CampaignMetric
from app.schemas.campaign import CampaignIngestRecord
from app.tools.kpi_calculator import calculate_kpis


def ingest_campaign_rows(db: Session, records: list[CampaignIngestRecord]) -> int:
    db.add_all(CampaignMetric(**record.model_dump()) for record in records)
    db.commit()
    return len(records)


def campaign_metrics(db: Session, campaign_id: str) -> dict:
    rows = (
        db.query(CampaignMetric).filter(CampaignMetric.campaign_id == campaign_id).all()
    )
    if not rows:
        raise ValueError(f"No metrics found for campaign {campaign_id}")
    kpis = calculate_kpis(rows)
    return {"campaign_id": campaign_id, **kpis.__dict__}


def recent_insights(db: Session, limit: int = 20) -> list[CampaignInsight]:
    return (
        db.query(CampaignInsight)
        .order_by(CampaignInsight.created_at.desc())
        .limit(limit)
        .all()
    )
