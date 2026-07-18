Parse the Apache-style access log at `/app/access.log` and write a JSON report to `/app/report.json`.

Success criteria:

1. `/app/report.json` exists and contains a single JSON object.
2. The object has exactly these keys: `total_requests`, `unique_ips`, and `top_path`.
3. `total_requests` is the number of non-empty log lines in `/app/access.log`.
4. `unique_ips` is the number of distinct client IP addresses, using the first field of each non-empty log line.
5. `top_path` is the request path with the highest request count, parsed from the quoted HTTP request field.
