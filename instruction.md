Analyze the Apache-style access log at `/app/access.log` and write the result to `/app/report.json`.

The output must be a valid JSON object with exactly these fields:

- `total_requests`: the total number of non-empty log entries
- `unique_ips`: the number of distinct client IP addresses
- `top_path`: the most frequently requested URL path

Success criteria:

1. `/app/report.json` exists, contains a valid JSON object, and has exactly the three fields listed above with the appropriate integer and string types.
2. `total_requests` is `6`.
3. `unique_ips` is `3`.
4. `top_path` is `"/index.html"`.
