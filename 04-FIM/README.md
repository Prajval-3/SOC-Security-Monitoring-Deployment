# 04 — File Integrity Monitoring (Wazuh Syscheck)

## 1. Project overview

This section documents Wazuh File Integrity Monitoring on the Kali Linux agent. Wazuh Syscheck events were searched in the dashboard using `rule.groups:syscheck` and `agent.id:002`. Observed events included file additions and deletions in monitored paths.

## 2. Introduction

File Integrity Monitoring (FIM) detects changes to selected files and directories. It helps security teams identify unexpected modifications to configuration files, application assets, scripts and other sensitive resources.

## 3. Problem statement

An attacker or unauthorized user may alter a file to establish persistence, change application behavior, weaken security settings or replace a legitimate binary. Without change monitoring, those modifications may remain unnoticed.

## 4. Technical theory — internal working

Wazuh Syscheck maintains information about monitored files and compares current observations with its baseline. Depending on configuration and platform, it can track metadata such as file size, permissions, ownership, timestamps and cryptographic hashes. When a difference is found, it can report additions, modifications or deletions.

- **Scheduled scan:** checks paths at a configured interval.
- **Scan on start:** performs a scan when the agent starts, if enabled.
- **Real-time monitoring:** uses supported operating-system facilities to detect changes promptly in selected paths.
- **Alert generation:** changes are represented as events and evaluated by Wazuh rules.

A hash change proves file content changed; it does not by itself prove malicious intent. A legitimate update can also change a hash.

## 5. Architecture and environment

FIM was configured on the Kali Linux Wazuh agent. The Wazuh manager/dashboard was on Ubuntu. The available configuration screenshot showed Syscheck enabled, a frequency of 43200 seconds (12 hours), scan-on-start enabled, alert-new-files enabled, and monitored paths including a Desktop folder and `/var/www`. A lab path was also shown with real-time monitoring. Confirm exact path spelling and options from the final redacted configuration before publishing screenshots.

## 6. Deployment in this lab

The Wazuh agent configuration file used was `/var/ossec/etc/ossec.conf`. The user reported the FIM integration completed and demonstrated file-change events in the dashboard. This section describes that observed work and does not assume every possible FIM feature was enabled.

## 7. Configuration concepts

Typical Syscheck options include `disabled`, `frequency`, `scan_on_start`, `alert_new_files`, monitored directory entries, recursion depth, real-time monitoring and ignore lists. Use precise monitored paths and avoid monitoring high-churn directories unless there is a clear reason. Configuration changes should be validated and the agent restarted only after saving a backup.

## 8. Commands and queries

Examples for a Linux agent:

| Example | Purpose |
|---|---|
| `sudo nano /var/ossec/etc/ossec.conf` | Edit the agent configuration |
| `sudo systemctl restart wazuh-agent` | Apply a validated configuration change |
| `sudo systemctl status wazuh-agent` | Confirm agent service state |
| `sudo tail -f /var/ossec/logs/ossec.log` | Review agent operational messages |
| `rule.groups:syscheck` | Find Syscheck/FIM alerts in Wazuh |
| `agent.id:002` | Narrow the search to the observed agent ID |

Do not run commands blindly on a production endpoint. The commands are operational examples; confirm the actual agent service and file path.

## 9. Agent communication

The endpoint detects or discovers a change and reports event information through the Wazuh agent to the manager. If the agent is disconnected, events may not appear promptly in the dashboard. Local agent logs help distinguish detection/configuration problems from transport problems.

## 10. Log collection and analysis

Useful fields may include file path, event type, previous and current hashes, size, permissions, ownership and timestamp. The exact fields depend on event type and platform. Analysts should compare the file change with approved change windows, package updates, user activity and related process events.

## 11. Detection logic

FIM alerts may indicate file added, modified or deleted. Detection becomes more useful when monitoring is scoped to high-value paths and alerts are correlated with process creation, authentication and change-management records.

## 12. Practical implementation

The Wazuh dashboard was filtered using `rule.groups:syscheck` and `agent.id:002`; the agent was displayed as `Linux1`. Observed events included additions for `demo5.txt`, `demo2.txt`, and `malware2.sh`, plus temporary-file add/delete activity. The filename `malware2.sh` alone is not proof that the file was malicious.

## 13. Results and observations

The dashboard showed Syscheck events for file additions and deletions. The selected time range displayed a large number of events (the previously observed view showed 500 hits). Hit counts vary with selected time range and should not be used as a fixed performance claim.

## 14. Enterprise applications

FIM is used to monitor critical operating-system files, application configuration, web content, security policy files, scheduled-task locations and sensitive directories. It can support change control, compliance evidence, integrity validation and incident investigation.

## 15. Real-world scenarios

- A web server file changes outside a release window: validate the deployment record, owner, hash and related web requests.
- A security configuration file is modified: identify the user/process, compare with approved baseline and assess whether security controls were weakened.
- A new executable appears in a sensitive directory: inspect hash, signature, origin and process execution history.

## 16. SOC Analyst L1 workflow

Confirm endpoint and time; identify changed path and operation; compare old/new metadata or hash; check change-management approval; correlate with user logon and process events; assess file criticality; record findings; escalate unexplained or suspicious changes.

## 17. Troubleshooting

- **No events:** check monitored path, permissions, scan interval, agent status and time range.
- **Events delayed:** distinguish scheduled scan from real-time monitoring; check agent connectivity.
- **Too many events:** narrow monitored paths and review volatile directories.
- **Config not applied:** check XML syntax, save location, agent logs and restart status.
- **Missing files:** confirm recursion and ignore settings.

## 18. Security best practices

Monitor high-value paths, restrict write access, protect agent configuration, use secure change control, tune exclusions carefully and preserve alert evidence. Never assume a file is malicious solely because its name appears suspicious.

## 19. Limitations and improvements

FIM can generate noise on frequently changing directories and may not identify the reason for a change. It should be correlated with process, identity and application logs. Improvements include a documented benign modification test, hash comparison, a change-window comparison and a clearly recorded real-time versus scheduled-scan distinction.

## 20. Learning outcomes

The lab demonstrates Syscheck configuration concepts, file-change monitoring, dashboard filtering and evidence interpretation. It also shows the difference between detecting a change and proving that the change was malicious.

## 21. Evidence gallery

The following original lab screenshots were selected from the integration evidence repository and copied into the central `Evidence/` folder.

### Kali Linux Wazuh agent FIM configuration

![FIM configuration on Kali Linux agent](../Evidence/fim-kali-agent-configuration.png)

This screenshot shows Syscheck enabled, a 12-hour scan interval (`43200` seconds), scan-on-start, new-file alerts, and monitored directories including the lab FIM directory and `/var/www`. It is evidence of the displayed configuration, not a guarantee that every directory or FIM capability was covered.

### File-change events in Wazuh

![Wazuh FIM file-change events](../Evidence/fim-wazuh-file-change-alerts.png)

The Wazuh File Integrity Monitoring Events view is filtered for `rule.groups:syscheck` and agent ID `002` (Linux1). The visible events include files added and deleted, demonstrating that file-change telemetry reached the Wazuh dashboard during the selected time range.
