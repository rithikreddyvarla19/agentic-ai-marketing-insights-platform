import csv
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.db.session import create_session_factory
from app.models import CampaignMetric


def main() -> None:
    _, session_factory = create_session_factory()
    data_path = ROOT / "data" / "sample_marketing_events.csv"
    with session_factory() as db, data_path.open(newline="") as handle:
        rows = [CampaignMetric(**row) for row in csv.DictReader(handle)]
        for row in rows:
            row.event_date = date.fromisoformat(str(row.event_date))
            row.impressions = int(row.impressions)
            row.clicks = int(row.clicks)
            row.conversions = int(row.conversions)
            row.spend = float(row.spend)
            row.crm_leads = int(row.crm_leads)
        db.query(CampaignMetric).delete()
        db.add_all(rows)
        db.commit()
    print(f"Seeded {len(rows)} campaign metric rows.")


if __name__ == "__main__":
    main()
