from schema import AppResearch

# fake example just to confirm the schema validates correctly
example = AppResearch(
    app="Stripe",
    category="Finance and Fintech",
    one_liner="Payments and billing infrastructure API",
    auth_methods=["API key"],
    self_serve="free",
    api_surface="REST",
    api_breadth="Broad — payments, subscriptions, customers, webhooks",
    mcp_exists=False,
    mcp_link=None,
    buildability_verdict="ready",
    main_blocker=None,
    evidence_url="https://docs.stripe.com/api/authentication",
    confidence=5,
    notes="Well documented, clear self-serve API key auth"
)

print(example.model_dump_json(indent=2))