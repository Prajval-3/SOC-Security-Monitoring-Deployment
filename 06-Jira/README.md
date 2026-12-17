# 06 — Wazuh Alert Integration with Jira Service Management

## 1. Project overview

This section documents the custom integration used to pass selected Wazuh alerts to Jira Service Management. The integration was tested and created Jira issue `OPS-1`, titled “Test Jira API connection from Wazuh”. Jira also displayed Wazuh alert tickets, including a Sysmon Event ID 1 process-creation alert.

## 2. Introduction

A SIEM identifies and prioritizes events, while case-management software helps teams assign ownership, record investigation notes, track status and document resolution. Connecting the two reduces manual copying and provides a traceable work queue.

## 3. Problem statement

If analysts must manually recreate every alert as a ticket, important context can be lost and response may be delayed. Automation can create a structured case for qualifying alerts, while analysts remain responsible for validation and decisions.

## 4. Technical theory — internal working

1. Wazuh evaluates incoming events and generates alert JSON.
2. An integration configuration selects the alert format and threshold/conditions.
3. The custom integration script receives the alert payload.
4. The script parses relevant fields and maps them to a Jira issue payload.
5. The script authenticates to Jira using an API credential.
6. It sends an HTTPS request to the Jira REST API.
7. Jira validates the request and creates an issue if the project, fields and permissions are valid.
8. The issue key and response can be used for tracking and troubleshooting.

HTTP status codes and response bodies are important: a successful request must be confirmed from the API response and the created issue, not assumed from script execution alone.

## 5. Architecture and environment

The Wazuh manager and integration configuration were on Ubuntu. The custom integration was named `custom-jira`. The captured configuration showed JSON alert format and a configured integration level threshold of 3. A Python script parsed alert data and sent a Jira issue-creation request. The exact project key, endpoint and account details are intentionally not reproduced here.

## 6. Deployment and validation

The custom integration was tested. A Jira issue titled “Test Jira API connection from Wazuh” was created with key `OPS-1`. Jira also displayed Wazuh-generated alert tickets, including a Sysmon Event ID 1 process-creation alert. This documents successful ticket creation, not a guarantee that every alert type or failure condition is handled.

## 7. Configuration concepts

The integration configuration identifies the integration name, alert format, minimum alert level and script location/arguments as supported by the installed Wazuh version. The Python script must parse JSON defensively, map only necessary fields, handle missing values, use secure authentication and log errors without printing secrets.

## 8. Commands and safe code examples

Do not publish or reuse the original raw script if it contains an API token, email address or private Jira tenant URL. A safe conceptual example is:

```python
import os
import requests

jira_base_url = os.environ["JIRA_BASE_URL"]
jira_user = os.environ["JIRA_USER_EMAIL"]
jira_token = os.environ["JIRA_API_TOKEN"]

# Build the issue payload from validated alert fields.
# Keep project key and issue type in non-secret configuration.
# Send the request over HTTPS and handle non-success responses.
```

The example intentionally omits a complete live request and real project values. Store secrets in a protected environment or secret manager, never in a public repository.

## 9. Data flow and authentication

Wazuh passes alert data to the integration script. The script extracts fields needed for triage, constructs a Jira issue payload and authenticates to the REST API. Authentication should use a dedicated account/token with minimum necessary project permissions. Never hardcode a token in source code or print it in logs.

## 10. Alert parsing and field mapping

Useful alert fields may include rule ID, description, level, timestamp, agent name/ID, location and selected event details. The script should handle absent or nested fields safely and avoid copying large raw payloads or sensitive information into Jira. Include a direct link to the alert only if the URL is valid and safe for the intended Jira users.

## 11. Triggering and alert quality

A minimum alert level reduces low-priority ticket noise but can also exclude useful events. Threshold selection should reflect operational needs and be tuned after observing alert volume. Duplicate prevention, issue assignment, priority mapping and escalation rules are additional production features that require explicit implementation.

## 12. Practical implementation

The recorded integration was named `custom-jira`, used JSON alert format and showed a level threshold of 3. The Python integration parsed alert JSON and submitted an issue-creation request. Test issue `OPS-1` confirmed that the API connection and issue creation worked for the test case.

## 13. Results and observations

Jira contained the test issue and additional Wazuh alert tickets. One visible example was a Sysmon Event ID 1 process-creation alert, rule ID 100503, associated with an endpoint agent. The actual command line and sensitive account fields should be omitted from public screenshots unless reviewed and redacted.

## 14. Enterprise applications

Organizations connect SIEM platforms to Jira or other service-management tools to create incidents, assign owners, track service-level targets, record investigation evidence, request containment, coordinate IT remediation and maintain audit trails.

## 15. Real-world scenarios

- High-priority endpoint alert: create an issue, assign to the endpoint/security queue and attach relevant event metadata.
- FIM change on a critical server: create a ticket for validation against approved change activity.
- Network IDS alert: create a case only when severity/context justifies analyst action; include source, destination and sensor context.

## 16. SOC Analyst L1 workflow

Review the created ticket; validate that the alert is genuine and not duplicated; enrich the issue with host/user/time/context; assign or escalate according to playbook; update investigation notes; preserve evidence; and close only after the required checks and approvals.

## 17. Troubleshooting

- **401/403:** verify credential validity, account permissions and project access; rotate exposed credentials.
- **400:** inspect required Jira fields, project key, issue type and payload structure.
- **404:** verify the REST endpoint and project/resource identifiers.
- **No ticket:** check Wazuh integration threshold, script execution, file permissions, manager logs and network connectivity.
- **Malformed issue:** validate JSON parsing and field mapping.
- **Duplicate tickets:** implement a stable deduplication key only after defining operational requirements.

## 18. Security best practices

Never commit API tokens, passwords, private tenant URLs or raw credential dialogs. Use environment variables or a secrets manager, least-privilege API access, HTTPS, token rotation, sanitized logs and careful screenshot review. If a real token was exposed, revoke/rotate it immediately.

## 19. Limitations and improvements

A basic create-issue script may not provide deduplication, retries, rate-limit handling, update/close synchronization, rich enrichment or robust monitoring. Improvements include structured error handling, retry with backoff, alert-to-issue correlation IDs, safe logging, ticket assignment, priority mapping and documented failure tests.

## 20. Learning outcomes

The integration demonstrates how alert JSON can be transformed into a ticketing workflow using Python and a REST API. It connects detection engineering to case management while highlighting secure credential handling and the need for analyst validation.

## 21. Evidence gallery

### Wazuh custom Jira integration configuration (redacted)

![Redacted Wazuh Jira integration configuration](../Evidence/jira-wazuh-integration-config-redacted.png)

The screenshot shows the `custom-jira` integration block, JSON alert format and configured level threshold. The API-token creation dialog and credential-bearing script are intentionally excluded.

### Test issue created from Wazuh integration

![Jira test issue OPS-1](../Evidence/jira-test-issue-OPS-1.png)

The Jira queue shows issue `OPS-1`, titled **Test Jira API connection from Wazuh**, with status Open. The reporter name is retained as attribution to the user's own lab account.

### Wazuh alert tickets in Jira

![Jira queue containing Wazuh alert tickets](../Evidence/jira-wazuh-alert-ticket-queue.png)

The captured queue includes Wazuh-generated work items, including a Sysmon Event ID 1 process-creation alert. This supports the observed alert-to-ticket workflow.

### Sysmon Event ID 1 ticket details

![Jira Sysmon process-creation ticket details](../Evidence/jira-sysmon-event1-ticket-details.png)

The ticket view records rule ID `100503`, alert level `10`, agent name `Agent1` and agent ID `001`. These are the values visible in the screenshot.

### Jira ticket status workflow

![Jira ticket board showing workflow status](../Evidence/jira-ticket-status-workflow.png)

The board shows a Wazuh Sysmon ticket in the **In Progress** column, demonstrating a status transition in the Jira work-management view. The screenshot does not show a completed closure in the Done column.
