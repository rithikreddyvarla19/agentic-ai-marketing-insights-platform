from fastapi import FastAPI

from app.api.routes import router
from app.db.session import create_session_factory


def create_app(database_url: str | None = None) -> FastAPI:
    app = FastAPI(
        title="Agentic AI Marketing Insights Platform",
        version="0.1.0",
        description="FastAPI service for mock agentic marketing analytics workflows.",
    )
    engine, session_factory = create_session_factory(database_url)
    app.state.engine = engine
    app.state.SessionLocal = session_factory
    app.include_router(router)
    return app


app = create_app()
