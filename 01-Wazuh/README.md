# 01 — Wazuh SIEM and XDR Platform

## 1. Project overview

This section documents Wazuh as the central security monitoring platform in the lab. The Wazuh manager and dashboard are hosted on the Ubuntu VM. Wazuh agents were installed on Windows and Kali Linux environments and were visible as connected agents.

## 2. Introduction

Wazuh is an open-source security platform combining endpoint security monitoring, log analysis, threat detection, configuration assessment, vulnerability detection, and file integrity monitoring capabilities. In a SOC, it provides a central place to search endpoint events and investigate rule-generated alerts.

## 3. Problem statement

Without central monitoring, useful evidence is scattered across operating-system event logs, application logs, network sensors and individual machines. Analysts may miss activity or spend excessive time switching systems. A SIEM centralizes supported telemetry and applies consistent parsing and detection logic.

## 4. Technical theory — internal working

- **Agent:** runs on a monitored endpoint, collects configured logs and security data, and communicates with the manager.
- **Manager:** receives agent data, decodes events, evaluates rules, and generates alerts when conditions match.
- **Decoders:** identify event structure and extract fields such as source, user, process or event type.
- **Rules:** apply conditions and relationships to parsed fields. Rule level communicates alert priority, not certainty that an incident occurred.
- **Indexer:** stores searchable event and alert data.
- **Dashboard:** provides search, filtering, visualizations and investigation views.
- **Syscheck:** Wazuh's FIM component monitors selected paths for changes.
- **Integrations:** qualifying alerts can be passed to external systems such as ticketing platforms.

A detection is an investigative lead. Analysts must validate context, asset criticality, user intent, baseline behavior and corroborating telemetry.

## 5. Architecture and environment

| Component | Lab placement | Role |
|---|---|---|
| Wazuh manager/dashboard | Ubuntu VM | Central analysis and user interface |
| Wazuh agent | Kali Linux VM | Endpoint event collection and FIM |
| Wazuh agent | Windows environment | Windows endpoint telemetry |
| Suricata | Kali Linux VM | Network IDS telemetry source |
| Jira integration | Ubuntu manager integration configuration | Ticket creation from qualifying alerts |

The exact IPs, ports, agent IDs and network adapter mode should be taken from sanitized screenshots/configuration, not guessed.

## 6. Deployment in this lab

The Wazuh manager/dashboard was already deployed on Ubuntu. Agents were installed from Windows PowerShell and the Kali terminal. The dashboard showed connected agents. This portfolio focuses on integration, event visibility and investigation rather than repeating an installation walkthrough.

## 7. Configuration concepts

A Wazuh agent configuration defines which local sources and paths are monitored and how the agent communicates with its manager. Manager-side configuration controls analysis, integrations and other services. Configuration changes should be backed up, syntax-checked where supported, and followed by a controlled service restart and validation.

Do not copy a configuration file from another machine blindly: paths, operating-system sections, manager address and enabled modules must match the endpoint.

## 8. Commands and queries

The following are standard operational examples; run only when appropriate for the installed OS/version.

| Example | Purpose |
|---|---|
| `sudo systemctl status wazuh-agent` | Check the agent service state on Linux |
| `sudo systemctl restart wazuh-agent` | Restart the Linux agent after a validated configuration change |
| `sudo tail -f /var/ossec/logs/ossec.log` | Follow the agent/manager local operational log where present |
| `rule.groups:suricata` | Dashboard query used in this lab to find Suricata-related alerts |
| `rule.groups:syscheck` | Dashboard query used in this lab to find FIM/Syscheck events |
| `agent.id:002` | Additional filter used in the observed FIM investigation |

Commands are examples, not a claim that every command was run in the recorded session. Verify service names and paths for the installed version.

## 9. Agent communication

Agents establish an authenticated relationship with the manager and send configured telemetry. Connectivity depends on correct manager address, enrollment/registration, network reachability, firewall policy, time synchronization and compatible configuration. A dashboard status of active/connected is a useful first check, but it does not prove every desired log source is being collected.

## 10. Log collection and analysis

Logs become useful only when the source is configured, the event is generated, the collector reads it, transport succeeds, parsing succeeds and the event is searchable. Analysts should inspect timestamps, agent identity, rule ID, rule description, source fields and raw event content where available.

## 11. Detection rules and alerts

Wazuh rules match event fields and conditions. A rule level helps prioritize work, but severity must be interpreted with context. A high-level alert may be benign in a lab; a low-level event may be important when it affects a critical asset or repeats in a suspicious pattern.

## 12. Practical implementation

In this lab, Windows and Kali agents were connected to the Ubuntu-hosted manager. Suricata-related alerts were searched using `rule.groups:suricata`; Syscheck events were searched using `rule.groups:syscheck` and the agent filter `agent.id:002`. The custom Jira integration is documented separately.

## 13. Results and observations

Available observations include connected agents in the dashboard, Suricata-related event visibility, and Syscheck file-change events. A FIM search returned many events in the selected dashboard time range, including additions and deletions. Exact hit counts are time-range dependent and should not be presented as a permanent performance metric.

## 14. Enterprise applications

Organizations use SIEM platforms to centralize endpoint logs, investigate suspicious process activity, monitor policy changes, identify malware indicators, detect account misuse, support compliance evidence and coordinate incident response. Larger deployments use role-based access, retention controls, asset groups, tuned rules, redundant infrastructure and documented escalation paths.

## 15. Real-world scenarios

- A new executable appears in a monitored directory: FIM provides a change event; the analyst checks owner, path, hash, timestamp and related process telemetry.
- A workstation launches an unusual command interpreter: endpoint telemetry can provide process context; the analyst validates parent process, user, command line and preceding activity.
- A network sensor detects reconnaissance: the analyst correlates the alert with endpoint identity, asset role and other traffic before escalating.

## 16. SOC Analyst L1 workflow

1. Read the alert description and identify the affected agent.
2. Confirm timestamp and dashboard time range.
3. Review raw event fields and rule context.
4. Determine whether the activity is expected or authorized.
5. Search related events around the same time and endpoint.
6. Record evidence and a concise timeline.
7. Escalate suspicious or unresolved activity using the organization's procedure.
8. Close only when evidence and policy support closure.

## 17. Troubleshooting

- **Agent disconnected:** check service state, manager address, DNS/network reachability, firewall, enrollment and agent log.
- **No events:** verify source configuration, file path, permissions, event generation and time range.
- **Events not parsed:** inspect raw event format and decoder/rule support.
- **Dashboard appears empty:** confirm indexer health, selected time range, filters and data source.
- **Duplicate/noisy alerts:** review rule conditions and expected baseline before tuning.

## 18. Security best practices

Use least privilege, restrict dashboard access, protect agent keys, patch components, limit exposed management ports, secure backups, synchronize time, monitor service health and never publish credentials or sensitive event data.

## 19. Limitations and improvements

A home lab has limited endpoint diversity, traffic volume, retention, redundancy and realistic user behavior. Future improvements include documenting exact network topology, testing additional log sources, building custom detection rules, adding controlled benign/malicious simulations in isolated systems, measuring alert quality and documenting incident closure.

## 20. Learning outcomes

This work demonstrates the relationship between agents, a central manager, rule-based alerting, dashboard investigation, endpoint telemetry and integrations. It also reinforces that a connected agent alone is not proof of complete monitoring: each source needs separate validation.

## 21. Evidence gallery

### Wazuh overview — two active agents

![Wazuh overview showing two active agents and alert severity counts](../Evidence/wazuh-two-active-agents-alert-overview.png)

The captured overview shows two active agents and the alert-severity summary for the selected dashboard period. This is a point-in-time lab snapshot, not a long-term availability or detection-rate metric.

### Windows 11 configuration assessment

![Wazuh CIS Windows 11 configuration assessment](../Evidence/wazuh-windows-cis-assessment-results.png)

The screenshot shows a CIS Microsoft Windows 11 Enterprise Benchmark assessment with passed, failed and not-applicable checks. The displayed score is 26% for that captured assessment. This is a baseline finding, not evidence of full compliance; failed checks require review and remediation before any compliance claim.
