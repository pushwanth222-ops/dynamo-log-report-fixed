import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
EXPECTED_KEYS = {"total_requests", "unique_ips", "top_path"}


def load_report():
    with REPORT_PATH.open(encoding="utf-8") as report_file:
        return json.load(report_file)


def test_criterion_1_report_is_valid_json_object_with_exact_fields():
    """Criterion 1: /app/report.json is a valid JSON object with exactly the required fields."""
    assert REPORT_PATH.exists(), "/app/report.json was not created"
    report = load_report()
    assert isinstance(report, dict), "report must be a JSON object"
    assert set(report.keys()) == EXPECTED_KEYS, "report has missing or extra fields"


def test_criterion_2_total_requests_matches_log_entry_count():
    """Criterion 2: total_requests equals the number of non-empty log entries."""
    report = load_report()
    assert isinstance(report["total_requests"], int), "total_requests must be an integer"
    assert report["total_requests"] == 6


def test_criterion_3_unique_ips_matches_distinct_clients():
    """Criterion 3: unique_ips equals the number of distinct first-field client IPs."""
    report = load_report()
    assert isinstance(report["unique_ips"], int), "unique_ips must be an integer"
    assert report["unique_ips"] == 3


def test_criterion_4_top_path_matches_most_requested_path():
    """Criterion 4: top_path equals the most frequent request path."""
    report = load_report()
    assert isinstance(report["top_path"], str), "top_path must be a string"
    assert report["top_path"] == "/index.html"
