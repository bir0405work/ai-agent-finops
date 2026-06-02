# DESIGN_SPEC.md

## Overview
This AI agent specializes in FinOps integration and SRE monitoring for the Google Cloud Platform (GCP). It assists users by analyzing billing data, reviewing cloud costs, and diagnosing SRE monitoring alerts to provide actionable recommendations.

## Example Use Cases
1. **User:** "Why did my cloud costs spike yesterday?"
   **Agent:** Retrieves the latest billing data, analyzes the usage, and identifies the exact service (e.g., Cloud Run or BigQuery) responsible for the spike.
2. **User:** "We have a high latency alert on our frontend."
   **Agent:** Retrieves the latest metrics from Cloud Monitoring, checks the logs for errors, and provides a root cause analysis with mitigation steps.

## Tools Required
1. **Cloud Billing API Tool:** Read-only access to query current billing usage and cost history.
2. **Cloud Monitoring API Tool:** Read-only access to query active alerts, metrics, and logs.

## Constraints & Safety Rules
1. **Read-Only Actions:** The agent must never perform any destructive or modifying operations. It cannot create, delete, or modify any infrastructure.
2. **Focus:** The agent should refuse to answer queries unrelated to FinOps or SRE monitoring.

## Success Criteria
- The agent can successfully run locally in prototype mode.
- The agent correctly invokes the defined tools when prompted about costs or monitoring.
