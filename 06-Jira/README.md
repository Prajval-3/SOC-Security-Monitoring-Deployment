# 06 — Wazuh Alert Integration with Jira Service Management

## Purpose

A ticketing or service-management platform helps a SOC track alerts through review, assignment, investigation, and closure. This lab connects selected Wazuh alerts to Jira Service Management so that alert information can become a trackable work item.

## Integration design shown in the lab

The Ubuntu Wazuh configuration screenshot shows a custom integration named `custom-jira`, a Jira REST API issue endpoint, JSON alert format, and a configured alert level threshold of 3. A Python script reads an alert JSON file, formats alert details, and sends a request to the Jira issue API using authenticated HTTP.

The public repository must not contain the Jira API token, password, or any credential-bearing configuration. The screenshot of the token-creation dialog is evidence of credential setup only and must not be uploaded in an unredacted form.

## Script behavior

The captured Python script:

1. Imports JSON alert data from the file path passed to it.
2. Extracts rule ID, alert level, description, timestamp, agent name/ID, and optional full log/location fields.
3. Builds a Jira issue payload with a project key, summary, description, and issue type.
4. Sends an HTTP POST request to the Jira issue endpoint using authentication.
5. Checks for successful HTTP response codes and reports failure or success.

The script should be further reviewed before publishing its source. Credentials must be loaded from a secure local environment or secret store, not hard-coded into a public file.

## Validation evidence

- A Jira work item titled “Test Jira API connection from Wazuh” was created (OPS-1).
- The Jira queue showed Wazuh-generated work items.
- A visible example titled “Wazuh Alert: Sysmon - Event 1: Process creation” showed alert metadata including rule ID 100503 and level 10.
- Other visible examples referred to suspicious Windows command-shell execution.

This supports that alert-to-Jira issue creation worked in the lab. It does not by itself prove that every alert type or every failure/retry condition has been tested.

## SOC workflow

A ticket gives the analyst a place to review alert details, assign ownership, add investigation notes, track status, and preserve a response record. The ticket should not be closed as a confirmed incident until the activity has been validated.

## Evidence and security

Only publish screenshots with tokens, email addresses, account identifiers, and other unnecessary personal details removed. Do not publish the original token screenshot or any script containing real credentials.
