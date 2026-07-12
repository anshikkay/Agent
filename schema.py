from pydantic import BaseModel
from typing import Optional, Literal

class AppResearch(BaseModel):
    app: str
    category: str
    one_liner: str
    auth_methods: list[str]
    self_serve: Literal["free", "trial", "paid_plan", "partner_gated", "unclear"]
    api_surface: Literal["REST", "GraphQL", "REST+GraphQL", "none", "unclear"]
    api_breadth: str
    mcp_exists: bool
    mcp_link: Optional[str]
    buildability_verdict: Literal["ready", "blocked_partial", "blocked"]
    main_blocker: Optional[str]
    evidence_url: str
    confidence: int
    notes: str