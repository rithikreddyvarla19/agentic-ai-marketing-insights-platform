from datetime import date, datetime
from typing import List

from pydantic import BaseModel, ConfigDict, Field


class CampaignIngestRecord(BaseModel):
    campaign_id: str
    channel: str
    segment: str
    event_date: date
    impressions: int = Field(ge=0)
    clicks: int = Field(ge=0)
    conversions: int = Field(ge=0)
    spend: float = Field(ge=0)
    crm_leads: int = Field(ge=0)


class CampaignIngestRequest(BaseModel):
    records: List[CampaignIngestRecord]


class CampaignMetricsResponse(BaseModel):
    campaign_id: str
    impressions: int
    clicks: int
    conversions: int
    spend: float
    crm_leads: int
    ctr: float
    conversion_rate: float
    cost_per_conversion: float


class AgentAnalyzeRequest(BaseModel):
    campaign_id: str


class AgentInsightResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    campaign_id: str
    agent_name: str
    summary: str
    recommendation: str
    created_at: datetime
