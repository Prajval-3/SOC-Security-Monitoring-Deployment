# 03 — Sysmon Windows Telemetry

## Purpose

Microsoft Sysmon is a Windows system service and driver that records detailed system activity in the Windows event log. It can provide security-relevant telemetry such as process creation, network connections, file creation, and other configured event types. It is commonly used with a SIEM to help analysts investigate endpoint behavior.

## Lab workflow

Sysmon was part of the Windows monitoring work in this lab. Evidence from the Jira queue shows Wazuh alerts titled **“Sysmon - Event 1: Process creation”**, including a work item whose description identifies rule ID 100503 and alert level 10. This confirms that at least one Sysmon-related process-creation alert reached the Jira workflow.

The complete Sysmon configuration, event-channel collection settings, and exact Windows agent mapping should be added from the corresponding sanitized screenshots/configuration before claiming every Sysmon event type is being collected.

## Event 1 — Process creation

Sysmon Event ID 1 records process creation. Depending on the configuration and available event fields, an analyst can examine details such as the process image, command line, parent process, user, and process identifiers. These fields help establish what ran, who started it, and what launched it.

A process-creation event is not inherently malicious. Analysts look for suspicious command lines, unusual parent-child relationships, unexpected execution paths, unusual user context, and correlation with other telemetry.

## Lab evidence

- Jira work item titled “Wazuh Alert: Sysmon - Event 1: Process creation”.
- The visible alert description included rule ID 100503 and level 10.
- Other Jira queue examples included Windows command-shell and suspicious command-shell execution alerts.

## SOC investigation checklist

1. Identify the endpoint and user.
2. Review process image and full command line when available.
3. Check the parent process and process relationship.
4. Establish whether the execution was expected and authorized.
5. Correlate with other Windows and network events.
6. Record findings and escalation decision in the ticket.

## Evidence to attach

Add sanitized screenshots of Sysmon installation/configuration, the relevant Windows event, Wazuh alert details, and the corresponding Jira ticket. Never publish personal account details or secrets.
