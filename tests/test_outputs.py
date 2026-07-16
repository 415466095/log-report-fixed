import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")
EXPECTED_KEYS = {"total_requests", "unique_ips", "top_path"}


def load_report():
    assert REPORT_PATH.exists(), "Missing /app/report.json"

    try:
        with REPORT_PATH.open(encoding="utf-8") as report_file:
            return json.load(report_file)
    except json.JSONDecodeError as exc:
        raise AssertionError("/app/report.json is not valid JSON") from exc


def test_success_criterion_1_report_schema():
    """Success criterion 1: the report is valid JSON with the exact schema."""
    report = load_report()

    assert isinstance(report, dict), "report must be a JSON object"
    assert set(report) == EXPECTED_KEYS, "report contains incorrect fields"
    assert type(report["total_requests"]) is int
    assert type(report["unique_ips"]) is int
    assert isinstance(report["top_path"], str)


def test_success_criterion_2_total_requests():
    """Success criterion 2: total_requests is 6."""
    assert load_report()["total_requests"] == 6


def test_success_criterion_3_unique_ips():
    """Success criterion 3: unique_ips is 3."""
    assert load_report()["unique_ips"] == 3


def test_success_criterion_4_top_path():
    """Success criterion 4: top_path is /index.html."""
    assert load_report()["top_path"] == "/index.html"
