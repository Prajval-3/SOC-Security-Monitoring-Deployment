# 03 — Microsoft Sysmon Windows Telemetry

## 1. Project overview

This section documents the observed Sysmon-to-Wazuh lab workflow. The reviewed screenshots show the Wazuh agent configured to collect the `Microsoft-Windows-Sysmon/Operational` channel, a successful Wazuh manager/rules update, and Sysmon events visible in Wazuh Threat Hunting. A separate Sysmon-related process-creation ticket was also discussed in the Jira evidence context.

## 2. Introduction

System Monitor (Sysmon), part of Microsoft Sysinternals, is a Windows system service and driver that records detailed system activity to the Windows Event Log. It is commonly used to provide endpoint telemetry for SIEM and threat-hunting workflows.

## 3. Problem statement

Basic Windows logs may not provide the process-level detail needed to reconstruct suspicious activity. Sysmon can record richer context such as process creation, hashes, parent process, network connections and selected file or registry events when enabled by configuration.

## 4. Technical theory — internal working

Sysmon's driver observes selected system activity and the service writes configured events to the Microsoft-Windows-Sysmon/Operational event channel. Event IDs represent event categories. For example, Event ID 1 records process creation and may include image path, command line, user, hashes, process GUID and parent-process details. Event ID 3 records network connections when enabled. Other event types cover drivers, image loads, file creation, registry activity and more.

Sysmon does not decide by itself that an event is malicious. A SIEM or analyst interprets event fields, correlates behavior and applies detection logic. A carefully maintained configuration is essential because collecting everything can create excessive volume while collecting too little creates blind spots.

## 5. Architecture and environment

The lab includes a Windows endpoint/agent and an Ubuntu-hosted Wazuh manager. Jira displayed a Wazuh alert described as Sysmon Event 1 process creation (rule ID 100503 was visible in the previously shared Jira context). Confirm the precise Windows host, agent ID, Sysmon version and collection configuration from final evidence.

## 6. Deployment and validation status

The uploaded lab evidence shows the Wazuh agent configuration including the `Microsoft-Windows-Sysmon/Operational` event channel, a successful Wazuh manager/rules update, and Sysmon events visible in Wazuh Threat Hunting. The event list includes process-creation activity (Event ID 1) and other Sysmon event types. This confirms these observed stages in the lab; it does not establish that every Sysmon event type was enabled or every Windows endpoint was fully monitored.

## 7. Configuration concepts

Sysmon configuration controls which event types are included or excluded and can filter by process, path, user, image or other event properties. A known community configuration may be a starting point, but it must be reviewed and tailored. Wazuh must be configured to collect the correct Windows event channel; merely installing Sysmon does not guarantee SIEM ingestion.

## 8. Commands and queries

Common Windows examples (run in an elevated PowerShell session where required):

| Example | Purpose |
|---|---|
| `Get-Service Sysmon*` | Check whether a Sysmon service is registered/running |
| `Get-WinEvent -LogName 'Microsoft-Windows-Sysmon/Operational' -MaxEvents 20` | Read recent Sysmon operational events |
| `wevtutil qe Microsoft-Windows-Sysmon/Operational /c:10 /rd:true /f:text` | Query recent events using Windows Event Utility |

These are standard examples, not a claim that each command was run in the user's recorded lab. Sysmon installation/update command syntax depends on the executable name and selected configuration file.

## 9. Event collection and transport

The Windows event channel is the source. The Wazuh agent's event-channel collection configuration determines whether relevant events are read and forwarded. Manager-side decoders and rules then determine how events are parsed and alerted. Validate the source channel, agent configuration, agent connectivity and dashboard event before concluding that collection works.

## 10. Log analysis

For process creation, useful fields include image, command line, user, process GUID, process ID, parent image, parent command line and hashes when available. Analysts should consider whether the parent-child relationship is expected, whether the binary path is trusted, and whether the command line is consistent with the user's activity.

## 11. Detection logic

Useful detections may identify unusual parent-child combinations, execution from temporary or user-writable directories, suspicious scripting engines, encoded commands, unexpected administrative utilities or processes communicating externally. Detection quality depends on baseline, event coverage and contextual enrichment.

## 12. Practical implementation

The screenshots show the Wazuh agent configuration with the `Microsoft-Windows-Sysmon/Operational` channel, a Wazuh manager/rules update completing successfully, and Sysmon events displayed in Wazuh Threat Hunting. The visible event list includes Event ID 1 process-creation entries. A separate Jira screenshot previously discussed showed a Sysmon-related ticket; its rule ID and ticket details should be documented in the Jira section using the corresponding sanitized evidence.

## 13. Results and observations

The available Wazuh screenshot shows a populated Sysmon event list in Threat Hunting, including process-creation and other event categories. This supports the conclusion that Sysmon telemetry was visible to the Wazuh investigation interface in this lab. The screenshot does not by itself establish complete endpoint coverage or that any displayed process was malicious.

## 14. Enterprise applications

SOC teams use Sysmon to investigate suspicious process trees, script execution, persistence, lateral movement, suspicious binaries and unusual network behavior. It is particularly valuable when combined with identity, EDR, firewall, DNS and SIEM telemetry.

## 15. Real-world scenarios

- Office software launches a command interpreter: review parent process, command line, user and document context.
- A process executes from a temporary directory: check file hash, signature, prevalence and related network activity.
- An unusual service or driver loads: validate change records and compare with endpoint baseline.

## 16. SOC Analyst L1 workflow

Confirm host/user/time; inspect event ID and process fields; validate parent-child relationship; check hash and file path; search nearby events for network, file or authentication activity; determine whether activity is authorized; preserve event identifiers and escalate suspicious behavior.

## 17. Troubleshooting

- **No Sysmon events:** check service state, event channel and configuration filters.
- **Events exist locally but not in Wazuh:** check agent event-channel configuration, agent logs and connectivity.
- **Missing fields:** inspect event version and configuration; not all event types contain identical fields.
- **High event volume:** tune configuration carefully and document excluded event types.

## 18. Security best practices

Use a maintained and reviewed configuration, protect event logs, restrict administrative access, monitor service health, synchronize time and avoid publishing usernames, command lines or internal host details that expose sensitive information.

## 19. Limitations and improvements

Sysmon is telemetry, not a complete endpoint prevention product. It can be bypassed or misconfigured and generates noise if poorly tuned. Further improvements include documenting the full Sysmon configuration policy, capturing a sanitized detailed Event ID 1 event view, and testing additional benign process scenarios.

## 20. Learning outcomes

This work connects Windows process telemetry to SIEM alerting and case management. It highlights why event context and process ancestry matter during endpoint triage.

## 21. Evidence gallery

The following original screenshots were selected from the integration evidence repository and copied into the central `Evidence/` folder:

### Wazuh agent event-channel configuration

![Wazuh Sysmon event-channel configuration](../Evidence/sysmon-wazuh-event-channel-config.png)

The screenshot shows the `Microsoft-Windows-Sysmon/Operational` event channel configured in the Wazuh agent configuration.

### Wazuh manager/rules update

![Wazuh manager and rules update](../Evidence/sysmon-wazuh-manager-rules-update.png)

The terminal output shows the Wazuh manager restarting successfully and reporting a healthy service after the rules update process.

### Sysmon events in Wazuh Threat Hunting

![Sysmon events in Wazuh Threat Hunting](../Evidence/sysmon-wazuh-threat-hunting-events.png)

The screenshot shows Sysmon events in the Wazuh Threat Hunting interface, including Event ID 1 process-creation entries. The event list is evidence of visibility, not proof that every event represents malicious activity.

Additional screenshots should be added only after checking them for personal identifiers, internal network details and credentials.
