Read the Apache-style access log located at /app/access.log and generate a JSON report at /app/report.json.

Success criteria:

1. Write a valid JSON object to /app/report.json.
2. Include a field named "total_requests" whose value is the total number of log entries in /app/access.log.
3. Include a field named "unique_ips" whose value is the number of distinct client IP addresses in the log.
4. Include a field named "top_path" whose value is the most frequently requested request path in the log.
