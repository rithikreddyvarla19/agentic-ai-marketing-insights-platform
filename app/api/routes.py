from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session

from app.agents.base import MarketingAgentOrchestrator
from app.schemas.campaign import (
    AgentAnalyzeRequest,
    AgentInsightResponse,
    CampaignIngestRequest,
    CampaignMetricsResponse,
)
from app.services.marketing_service import (
    campaign_metrics,
    ingest_campaign_rows,
    recent_insights,
)

router = APIRouter()


def get_db(request: Request):
    db = request.app.state.SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "agentic-ai-marketing-insights-platform"}


@router.post("/campaigns/ingest")
def ingest_campaigns(
    payload: CampaignIngestRequest, db: Session = Depends(get_db)
) -> dict:
    inserted = ingest_campaign_rows(db, payload.records)
    return {"inserted": inserted}


@router.get("/campaigns/{campaign_id}/metrics", response_model=CampaignMetricsResponse)
def get_campaign_metrics(campaign_id: str, db: Session = Depends(get_db)) -> dict:
    try:
        return campaign_metrics(db, campaign_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/agents/analyze", response_model=AgentInsightResponse)
def analyze_campaign(payload: AgentAnalyzeRequest, db: Session = Depends(get_db)):
    try:
        return MarketingAgentOrchestrator().analyze(db, payload.campaign_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.get("/agents/insights", response_model=list[AgentInsightResponse])
def list_insights(db: Session = Depends(get_db)):
    return recent_insights(db)


@router.get("/dashboard", response_class=HTMLResponse)
def dashboard() -> str:
    return """
    <html>
      <head><title>Marketing Insights Dashboard</title></head>
      <body>
        <h1>Agentic AI Marketing Insights</h1>
        <p>Use /campaigns/{campaign_id}/metrics and /agents/insights for live data.</p>
      </body>
    </html>
    """
