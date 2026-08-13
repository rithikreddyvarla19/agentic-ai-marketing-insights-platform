from sqlalchemy.orm import Session

from app.models import CampaignInsight
from app.tools.anomaly_detection import detect_anomalies
from app.tools.kpi_calculator import calculate_kpis
from app.tools.recommendation import recommend_budget_action
from app.tools.sql_query import SQLQueryTool


class MockLLM:
    def complete(self, prompt: str) -> str:
        return f"Mock LLM summary: {prompt}"


class CampaignPlannerAgent:
    name = "CampaignPlannerAgent"

    def plan(self, campaign_id: str) -> list[str]:
        return [
            f"Load metrics for {campaign_id}",
            "Calculate KPIs",
            "Detect anomalies",
            "Generate budget recommendation",
            "Persist memory for future campaign reviews",
        ]


class InsightGeneratorAgent:
    name = "InsightGeneratorAgent"

    def __init__(self, llm: MockLLM | None = None):
        self.llm = llm or MockLLM()

    def generate(self, campaign_id: str, kpis, anomalies: list[str]) -> str:
        anomaly_text = (
            " ".join(anomalies) if anomalies else "No major anomalies detected."
        )
        prompt = (
            f"{campaign_id} delivered {kpis.conversions} conversions at "
            f"${kpis.cost_per_conversion} CPA. {anomaly_text}"
        )
        return self.llm.complete(prompt)


class BudgetOptimizerAgent:
    name = "BudgetOptimizerAgent"

    def optimize(self, kpis, anomalies: list[str]) -> str:
        return recommend_budget_action(kpis, anomalies)


class MemoryAgent:
    name = "MemoryAgent"

    def remember(
        self,
        db: Session,
        campaign_id: str,
        agent_name: str,
        summary: str,
        recommendation: str,
    ) -> CampaignInsight:
        insight = CampaignInsight(
            campaign_id=campaign_id,
            agent_name=agent_name,
            summary=summary,
            recommendation=recommendation,
        )
        db.add(insight)
        db.commit()
        db.refresh(insight)
        return insight


class MarketingAgentOrchestrator:
    def __init__(self) -> None:
        self.planner = CampaignPlannerAgent()
        self.insights = InsightGeneratorAgent()
        self.optimizer = BudgetOptimizerAgent()
        self.memory = MemoryAgent()

    def analyze(self, db: Session, campaign_id: str) -> CampaignInsight:
        rows = SQLQueryTool(db).campaign_rows(campaign_id)
        if not rows:
            raise ValueError(f"No metrics found for campaign {campaign_id}")
        kpis = calculate_kpis(rows)
        anomalies = detect_anomalies(kpis)
        plan = "; ".join(self.planner.plan(campaign_id))
        summary = f"{plan}. {self.insights.generate(campaign_id, kpis, anomalies)}"
        recommendation = self.optimizer.optimize(kpis, anomalies)
        return self.memory.remember(
            db=db,
            campaign_id=campaign_id,
            agent_name="MarketingAgentOrchestrator",
            summary=summary,
            recommendation=recommendation,
        )
