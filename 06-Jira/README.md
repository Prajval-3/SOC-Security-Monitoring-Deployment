# 06 — Wazuh Alert Integration with Jira Service Management

## 1. Project overview

This section documents the custom integration used to pass selected Wazuh alerts to Jira Service Management. The original lab screenshots show Jira issue `OPS-1`, titled “Test Jira API connection from Wazuh”, and additional Wazuh alert tickets. The Python example currently in this repository was reconstructed from a screenshot and has not been tested in this pass.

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

The original lab screenshot shows a test issue titled “Test Jira API connection from Wazuh” with key `OPS-1`, and other Wazuh alert tickets. This is historical screenshot evidence; it does not validate the reconstructed Python example currently stored here.

## 7. Configuration concepts

The integration configuration identifies the integration name, alert format, minimum alert level and script location/arguments as supported by the installed Wazuh version. The Python script must parse JSON defensively, map only necessary fields, handle missing values, use secure authentication and log errors without printing secrets.

## 8. Configuration and Python script

The configuration screenshot shows the integration name `custom-jira`, JSON alert format, and level threshold `3`. The private Jira tenant address is not reproduced.

A sanitized version of the configuration shape is:

```xml
<integration>
  <name>custom-jira</name>
  <hook_url>https://YOUR-SITE.atlassian.net/rest/api/2/issue</hook_url>
  <alert_format>json</alert_format>
  <level>3</level>
</integration>
```

The original Python screenshot shows the script reading an alert JSON file, preparing a Jira issue with the project key `OPS` and issue type `Service request`, then submitting it with an HTTP POST request. The public-safe example is in [`wazuh_to_jira.py`](wazuh_to_jira.py). It follows that visible flow but uses environment variables for the Jira email, API token and issue endpoint. It is a sanitized example reconstructed from the screenshot, not a byte-for-byte copy of the original script.

Set these values in the environment used to run the integration:

- `JIRA_USER_EMAIL`
- `JIRA_API_TOKEN`
- `JIRA_ISSUE_URL`
- Optional: `JIRA_PROJECT_KEY` (defaults to `OPS`)
- Optional: `JIRA_ISSUE_TYPE` (defaults to `Service request`)

Do not place real credentials or the private tenant URL in the script or public configuration.

The placeholder names are also listed in [`.env.example`](.env.example). The local `.env` file is ignored by Git; do not commit it. The script requires the Python `requests` package and can be called with an alert JSON file, for example:

```bash
python3 -m pip install requests
python3 wazuh_to_jira.py /path/to/alert.json
```

This command is an example of how the sanitized script accepts an alert file; it is not a claim that this public example was executed in the lab.

## 9. Data flow and authentication

Wazuh passes alert data to the integration script. The script extracts fields needed for triage, constructs a Jira issue payload and authenticates to the REST API. Authentication should use a dedicated account/token with minimum necessary project permissions. Never hardcode a token in source code or print it in logs.

## 10. Alert parsing and field mapping

Useful alert fields may include rule ID, description, level, timestamp, agent name/ID, location and selected event details. The script should handle absent or nested fields safely and avoid copying large raw payloads or sensitive information into Jira. Include a direct link to the alert only if the URL is valid and safe for the intended Jira users.

## 11. Triggering and alert quality

A minimum alert level reduces low-priority ticket noise but can also exclude useful events. Threshold selection should reflect operational needs and be tuned after observing alert volume. Duplicate prevention, issue assignment, priority mapping and escalation rules are additional production features that require explicit implementation.

## 12. Practical implementation

The original configuration screenshot shows integration name `custom-jira`, JSON alert format and a level threshold of 3. The screenshot of issue `OPS-1` records a test issue in Jira. The reconstructed script has not been tested and is not represented as working.

## 13. Results and observations

Jira contained the test issue and additional Wazuh alert tickets. One visible Jira ticket (issue `OPS-1015`) contains a Sysmon Event ID 1 process-creation alert with rule ID `100503`, level `10`, and agent ID `001`. The ticket screenshot also exposes the private Jira tenant and account holder's name, so it is not included in the public evidence set.

**Rule provenance:** the available screenshot proves that rule ID `100503` appeared in the alert. It does not show the rule definition or establish who wrote it. Do not describe this as a personally authored custom rule unless the matching rule file and its source are checked. A separate lab screenshot shows a command downloading a SOCFortress rules script; that alone is not enough to attribute rule `100503` to that script.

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

## 21. Evidence and privacy

The Jira integration test and alert-to-ticket workflow are documented above and in [`Reports/Jira-integration-validation.md`](../Reports/Jira-integration-validation.md). Jira screenshots are intentionally not published because they exposed the account holder's name and private Atlassian workspace identifier. The API-token creation dialog and credential-bearing Python script are also excluded.


## Testing status of the reconstructed example

I checked the extracted description-building logic with a sample alert object. The syntax parse and sample-field assertions passed. I did not run the complete script, send an HTTP request, authenticate to Jira, or create a live ticket with this reconstructed file. It remains unverified and must not be described as a working integration until those tests are completed safely.
