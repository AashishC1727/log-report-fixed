import json
import re
from collections import Counter
from pathlib import Path


def expected_report():
    paths = Counter()
    ips = set()
    total = 0

    with open("/app/access.log") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            total += 1
            ips.add(line.split()[0])

            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def load_report():
    report_path = Path("/app/report.json")
    assert report_path.exists(), "report.json not found"

    with report_path.open() as f:
        return json.load(f)


def test_valid_json():
    """Success Criterion 1: Write a valid JSON object to /app/report.json."""
    report = load_report()
    assert isinstance(report, dict)


def test_total_requests():
    """Success Criterion 2: Report the total number of requests."""
    report = load_report()
    assert report["total_requests"] == expected_report()["total_requests"]


def test_unique_ips():
    """Success Criterion 3: Report the number of unique client IP addresses."""
    report = load_report()
    assert report["unique_ips"] == expected_report()["unique_ips"]


def test_top_path():
    """Success Criterion 4: Report the most frequently requested path."""
    report = load_report()
    assert report["top_path"] == expected_report()["top_path"]
