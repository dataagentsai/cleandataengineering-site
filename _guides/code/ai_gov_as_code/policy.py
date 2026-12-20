"""Governance rules as plain functions. Each returns a list of violations (empty = pass)."""
from datetime import date

MAX_REVIEW_AGE_DAYS = 180
MIN_PASS_RATE = 0.90
MAX_BIAS_GAP = 0.05


def check(system: dict, today: date) -> list[str]:
    v = []
    if system["risk_tier"] == "prohibited":
        v.append("prohibited use: cannot be deployed")
    if not system.get("owner"):
        v.append("no named owner")
    if system["risk_tier"] == "high":
        if not system.get("human_oversight"):
            v.append("high risk needs a human oversight step")
        if (today - date.fromisoformat(system["last_risk_review"])).days > MAX_REVIEW_AGE_DAYS:
            v.append("risk review older than 180 days")
        if system["evals"]["bias_gap"] > MAX_BIAS_GAP:
            v.append("bias gap above 0.05")
    if system["evals"]["pass_rate"] < MIN_PASS_RATE:
        v.append("eval pass rate below 0.90")
    if system["data"]["personal"] and system["data"]["region"] != "eu" and system["model"]["host"].endswith("-eu"):
        v.append("personal data region does not match model host")
    return v
