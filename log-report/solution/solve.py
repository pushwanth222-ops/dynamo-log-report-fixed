import json
import re
from collections import Counter
from pathlib import Path

log_path = Path("/app/access.log")
report_path = Path("/app/report.json")

path_counts = Counter()
unique_ips = set()
total_requests = 0
request_pattern = re.compile(r'"[A-Z]+\s+(\S+)\s+HTTP/[0-9.]+"')

with log_path.open(encoding="utf-8") as log_file:
    for line in log_file:
        line = line.strip()
        if not line:
            continue

        total_requests += 1
        unique_ips.add(line.split()[0])

        match = request_pattern.search(line)
        if match:
            path_counts[match.group(1)] += 1

if path_counts:
    highest_count = max(path_counts.values())
    top_path = sorted(path for path, count in path_counts.items() if count == highest_count)[0]
else:
    top_path = ""

report = {
    "total_requests": total_requests,
    "unique_ips": len(unique_ips),
    "top_path": top_path,
}

with report_path.open("w", encoding="utf-8") as report_file:
    json.dump(report, report_file, sort_keys=True)
    report_file.write("\n")
