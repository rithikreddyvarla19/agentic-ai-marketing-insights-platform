from sqlalchemy.orm import Session

from app.models import CampaignMetric


class SQLQueryTool:
    def __init__(self, db: Session):
        self.db = db

    def campaign_rows(self, campaign_id: str) -> list[CampaignMetric]:
        return (
            self.db.query(CampaignMetric)
            .filter(CampaignMetric.campaign_id == campaign_id)
            .order_by(CampaignMetric.event_date.asc())
            .all()
        )
