The working directory contains an Apache-style access log at `/app/access.log`. Write a small JSON summary report to `/app/report.json`.

Success criteria:

1. Create `/app/report.json` as a valid JSON object with exactly these fields: `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` must be the number of non-empty log entries in `/app/access.log`.
3. `unique_ips` must be the number of distinct client IP addresses, using the first field of each non-empty log entry.
4. `top_path` must be the request path that appears most often in the quoted HTTP request portion of the log. If there is a tie, use the lexicographically earliest path.
