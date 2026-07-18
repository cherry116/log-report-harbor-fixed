import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
EXPECTED_KEYS = {"total_requests", "unique_ips", "top_path"}
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def load_report():
    return json.loads(REPORT_PATH.read_text())


def test_report_exists_and_is_json_object():
    """Verifies instruction.md success criterion 1: /app/report.json exists and contains a single JSON object."""
    assert REPORT_PATH.exists(), "no report.json found"
    try:
        report = load_report()
    except json.JSONDecodeError as exc:
        raise AssertionError(f"report.json is not valid JSON: {exc}") from exc
    assert isinstance(report, dict), "report.json must contain a JSON object"


def test_report_has_exact_keys():
    """Verifies instruction.md success criterion 2: the JSON object has exactly the required keys."""
    report = load_report()
    assert set(report) == EXPECTED_KEYS, (
        f"expected keys {sorted(EXPECTED_KEYS)}, got {sorted(report)}"
    )


def test_total_requests():
    """Verifies instruction.md success criterion 3: total_requests counts non-empty log lines."""
    report = load_report()
    assert report.get("total_requests") == EXPECTED_TOTAL_REQUESTS


def test_unique_ips():
    """Verifies instruction.md success criterion 4: unique_ips counts distinct first-field client IPs."""
    report = load_report()
    assert report.get("unique_ips") == EXPECTED_UNIQUE_IPS


def test_top_path():
    """Verifies instruction.md success criterion 5: top_path is the most frequently requested path."""
    report = load_report()
    assert report.get("top_path") == EXPECTED_TOP_PATH
