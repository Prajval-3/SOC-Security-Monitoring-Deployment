# Jira Integration Validation — Wazuh Alerts to Work Items

## Objective

Validate that the custom Wazuh integration can create Jira Service Management work items from alert JSON.

## Configuration evidence

The captured Ubuntu Wazuh configuration showed:

- Integration name: `custom-jira`
- Alert format: JSON
- Configured integration level: `3`
- Jira REST API issue endpoint path ending in `/rest/api/2/issue/`

The captured Python script read an alert JSON file, formatted selected alert fields, constructed a Jira issue payload, and submitted an authenticated HTTP POST request. It checked for successful HTTP response codes and printed a result.

## Security handling

The original setup included a Jira API token and account credentials. Those values are intentionally excluded from this report and must never be committed to a public repository. Any public script version must load secrets from environment variables or another secure local secret store.

## Validation evidence

The Jira project showed a test work item:

- Key: `OPS-1`
- Summary: `Test Jira API connection from Wazuh`

The Jira queue also displayed Wazuh alert work items. A visible Sysmon example included:

- Summary: `Wazuh Alert: Sysmon - Event 1: Process creation`
- Rule ID: `100503`
- Alert level: `10`
- Agent name: `Agent1`
- Agent ID: `001`

Other visible queue examples referenced suspicious Windows command-shell execution.

## Analysis

The test issue and alert work items support that the Wazuh-to-Jira issue-creation workflow operated in the lab. The Sysmon example demonstrates that alert details were represented in the created Jira item.

This does not yet establish that all alert categories, network failure conditions, duplicate handling, retries, or high-volume behavior have been tested.

## SOC application

Integrating alerts with a ticketing system creates a trackable record for review and response. Analysts can assign ownership, document investigation findings, update status, and preserve a history of actions. The presence of a ticket is not proof of a confirmed incident; alert validation remains necessary.

## Evidence

Add redacted screenshots under `Evidence/Jira/`. Do not upload the API-token dialog, raw credentials, or a script containing real authentication values.
