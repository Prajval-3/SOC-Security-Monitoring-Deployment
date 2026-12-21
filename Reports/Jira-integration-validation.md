# Jira Integration Validation — Wazuh Alert to Work Item

## Objective
Validate that the custom Wazuh integration can submit alert information to Jira Service Management and create a trackable issue.

## Environment and design
- Wazuh manager/integration host: Ubuntu VM.
- Integration name: `custom-jira`.
- Alert format: JSON.
- Configured integration threshold shown: level `3`.
- Python script parses alert JSON and submits an issue-creation request to Jira's REST API.

Private endpoint, email and authentication values are intentionally omitted.

## Test result
The integration test created Jira issue `OPS-1`, titled “Test Jira API connection from Wazuh”. A separate ticket screenshot shows issue `OPS-1015` for a Sysmon Event ID 1 process-creation alert, with rule ID `100503`, level `10`, and agent ID `001`. Its timestamp in the ticket was `2026-12-09T13:53:35.157+0000`. The private Jira tenant and account details are not reproduced.

The screenshot confirms that rule ID `100503` appeared in the alert payload. It does not include the rule definition or show who authored it, so this portfolio does not claim that the rule was personally written.

## Technical interpretation
The test confirms that the tested integration path authenticated and created an issue for that test case. It does not prove every alert payload, failure mode, duplicate condition or update workflow is handled.

## Security handling
The original screenshots/script included authentication-related material. Do not publish those raw materials:
- Remove API tokens and passwords.
- Replace account details with placeholders.
- Never publish the token-creation dialog.
- Keep secrets outside source control (environment variables or a secrets manager).
- Rotate the token if it was exposed beyond the intended private environment.

## SOC workflow relevance
Automatic ticket creation can provide ownership, traceability and a place to record triage. An analyst must still validate the alert, add context, assign it appropriately and follow incident-response procedures.

## Evidence
Jira screenshots are intentionally withheld from the public repository because they exposed the account holder's name and private Atlassian workspace identifier. The API-token creation dialog and credential-bearing Python script are also excluded. The test result remains documented here without publishing account-specific screenshots.