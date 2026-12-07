import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "app"))

from services import create_request, assign_volunteer, build_daily_schedule, summarize_open_requests


def test_create_request_normalizes_high_priority():
    record = create_request("R1", "food", "urgent", "east")
    assert record["priority"] == "high"
    assert record["status"] == "open"


def test_assign_volunteer_matches_zone():
    req = create_request("R1", "food", "high", "east")
    volunteers = [{"id": "V1", "zones": ["east"], "active": True}]
    result = assign_volunteer(req, volunteers)
    assert result["volunteer_id"] == "V1"


def test_build_daily_schedule_orders_by_priority():
    requests = [
        create_request("R1", "food", "low", "east"),
        create_request("R2", "food", "high", "east"),
        create_request("R3", "food", "medium", "east"),
    ]
    ordered = build_daily_schedule(requests)
    assert [r["id"] for r in ordered] == ["R2", "R3", "R1"]


def test_summarize_open_requests_counts_only_open_items():
    requests = [
        create_request("R1", "food", "high", "east"),
        create_request("R2", "food", "medium", "west"),
    ]
    requests[1]["status"] = "closed"
    summary = summarize_open_requests(requests)
    assert summary == {"high": 1, "medium": 0, "low": 0}
