# 01 — Wazuh SIEM

## Purpose

Wazuh is an open-source security monitoring platform used to collect endpoint telemetry, analyze events, apply detection rules, and present alerts to an analyst. In a SOC, a SIEM helps centralize logs from multiple systems so analysts can search, correlate, prioritize, and investigate activity.

## Lab deployment

The Wazuh manager and dashboard are deployed on the Ubuntu VM. Wazuh agents have been connected from the Windows and Kali Linux endpoints. The manager/dashboard are **not** deployed on Kali Linux.

## How it works

1. A Wazuh agent collects configured endpoint data, such as log events and file-integrity changes.
2. The agent forwards collected data to the Wazuh manager.
3. The manager decodes events and evaluates them against configured rules.
4. Matching events are indexed and made searchable in the dashboard.
5. The analyst filters and reviews the event details.

## Investigation workflow used

The dashboard has been used to filter events by rule group and agent. Examples of filters used during the lab include:

- `rule.groups:syscheck` — review file-integrity monitoring events.
- `rule.groups:suricata` — review Suricata-related events.
- `agent.id:002` — narrow the view to the Linux agent shown in the FIM evidence.

A useful first-pass review checks the timestamp, agent name/ID, rule ID, rule description, severity level, and full event/log details. A rule match is an alert to investigate; it is not automatically proof of malicious activity.

## Observed lab evidence

- Wazuh dashboard showing the Linux agent's syscheck events.
- File additions and deletions visible in the event table.
- Suricata-related events previously reviewed through the Wazuh dashboard.
- Windows/Sysmon alerts subsequently represented in Jira Service Management.

## SOC relevance

This work demonstrates centralized event review, filtering by source and rule group, and the importance of validating an alert against its originating endpoint and supporting log data.

## Evidence to attach

Add sanitized screenshots showing the Wazuh dashboard, agent status, relevant search filters, and representative event details. Do not include passwords, API tokens, or sensitive account information.
