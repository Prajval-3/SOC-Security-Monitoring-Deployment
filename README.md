# SOC Security Monitoring Deployment

A hands-on security monitoring environment built around Wazuh, Suricata, Sysmon, File Integrity Monitoring (FIM), Nmap testing, and Jira Service Management alert handling.

This repository documents the deployment, configuration, validation, and investigation work carried out in a virtual lab. It is intended as a practical learning portfolio for Security Operations Center (SOC) workflows, especially entry-level alert monitoring and triage.

## Project status

This is a work-in-progress portfolio. The sections below distinguish work supported by the evidence collected so far from items that still need additional validation or documentation.

| Component | Current evidence/status |
|---|---|
| Wazuh SIEM | Manager/dashboard deployed on Ubuntu; Windows and Kali Linux agents have been connected in the lab. |
| Suricata NIDS | Deployed on the Kali Linux agent; Suricata events have been viewed in Wazuh. |
| Sysmon | Windows event collection has been configured/tested; Sysmon process-creation alerts have reached Jira. |
| File Integrity Monitoring | Syscheck configuration and file add/delete events are visible in Wazuh for the Linux agent. |
| Nmap validation | Nmap has been used from Kali Linux as a controlled lab test. Detection details are documented alongside the relevant network-monitoring evidence. |
| Jira Service Management | Wazuh-to-Jira integration has created work items; examples include Sysmon and Windows command-shell alerts. |

## Lab overview

The lab uses a Windows 11 host with virtual machines for Ubuntu and Kali Linux.

- **Ubuntu:** Wazuh manager and dashboard.
- **Kali Linux:** Wazuh agent and Suricata sensor; used for authorized lab-side Nmap testing and FIM tests.
- **Windows 11:** endpoint used for Windows monitoring and Sysmon event collection.
- **Jira Service Management:** receives selected Wazuh alerts as work items for triage and tracking.

The exact IP addresses, network mode, and final traffic paths will be recorded in the architecture document only after checking the corresponding configuration evidence. No credentials, API tokens, or private keys belong in this public repository.

## Repository map

- [Architecture](Architecture/README.md) — lab components and event flow.
- [01 — Wazuh SIEM](01-Wazuh/README.md) — manager, agents, alert search, and SIEM role.
- [02 — Suricata NIDS](02-Suricata/README.md) — network detection and Wazuh event visibility.
- [03 — Sysmon](03-Sysmon/README.md) — Windows telemetry and process-creation monitoring.
- [04 — File Integrity Monitoring](04-FIM/README.md) — syscheck configuration and file-change validation.
- [05 — Nmap Testing](05-Nmap/README.md) — controlled network scanning as a detection test.
- [06 — Jira Integration](06-Jira/README.md) — Wazuh alert forwarding and Jira work-item tracking.
- [Reports](Reports/README.md) — investigation notes and evidence index.

## How the monitoring workflow fits together

1. Endpoint and network-monitoring components generate security telemetry.
2. Wazuh agents collect configured endpoint logs and forward events to the Wazuh manager.
3. Wazuh decodes and evaluates incoming events against its rules, creating alerts when rule conditions are met.
4. The analyst reviews alert details such as timestamp, agent, rule ID, severity level, description, and supporting log data.
5. Selected alerts are forwarded to Jira Service Management so they can be tracked as work items.

Suricata contributes network intrusion-detection events. Sysmon contributes detailed Windows process and system activity. FIM contributes file and directory change events. Nmap is used as a controlled test activity to generate network traffic and validate monitoring visibility.

## SOC analyst relevance

This lab demonstrates practical exposure to:

- Reviewing SIEM events and filtering alerts by rule group and agent.
- Understanding endpoint telemetry from Windows and Linux systems.
- Recognizing network-monitoring events and validating sensor-to-SIEM visibility.
- Reviewing file-integrity events for unexpected file creation or deletion.
- Reading alert fields and relating them to the monitored endpoint.
- Sending selected alerts into an incident/work-item tracking workflow.
- Documenting observations, validation steps, and limitations without treating every alert as a confirmed incident.

## Evidence and documentation standard

Each component page explains its purpose, how it works, the lab implementation, validation performed, observed results, and relevance to SOC operations. Screenshots will be added to the relevant evidence locations after they are checked for secrets and unnecessary personal information.

**Security note:** This is a learning lab, not a production deployment. All scanning and testing must remain within systems and networks the lab owner is authorized to assess. API tokens, passwords, email credentials, private IP details not needed for explanation, and other secrets must be redacted.

## Next documentation improvements

- Add sanitized screenshots for each validated step.
- Record verified versions, network mode, and non-sensitive topology details.
- Add a detailed alert investigation report with the actual event fields.
- Record troubleshooting steps and any remaining configuration limitations.
