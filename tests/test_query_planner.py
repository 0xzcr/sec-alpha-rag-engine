"""Offline checks of the query planner: no SEC access, index or model needed."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "05_rag"))

from query_planner import plan_query  # noqa: E402


def test_numeric_question_is_routed_to_the_structured_store():
    plan = plan_query("What was Microsoft's revenue in 2025?")
    assert plan.companies == ["Microsoft"]
    assert plan.years == [2025]
    assert plan.metric == "total_revenue_musd"
    assert plan.mode == "numeric"


def test_aliases_and_tickers_resolve_to_companies():
    plan = plan_query("Compare operating cash flow for AAPL and tsla")
    assert set(plan.companies) == {"Apple", "Tesla"}
    assert plan.metric == "cash_flow_from_operating_activities_musd"


def test_explanatory_question_needs_filing_text():
    plan = plan_query("What risks are discussed in Apple's 10-K?")
    assert plan.companies == ["Apple"]
    assert plan.mode in {"narrative", "mixed"}


def test_years_outside_the_ingested_range_are_ignored():
    assert plan_query("Tesla net income in 2012 and 2024").years == [2024]
