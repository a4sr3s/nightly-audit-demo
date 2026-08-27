# nightly-audit-demo

A small Flask service used to demonstrate DigitalOcean Managed Agents.
A scheduled agent clones this repository every night, audits its dependencies for outdated versions and known vulnerabilities, runs a lint pass, and emails a summary report.

This repository intentionally contains outdated pinned dependencies and a few code-quality issues so the nightly report always has findings.

## Running locally

```bash
pip install -r requirements.txt
python app.py
```

## Endpoints

- `GET /status` - service health and config name.
- `GET /fetch?url=...` - fetches a URL and reports its status code and body length.
