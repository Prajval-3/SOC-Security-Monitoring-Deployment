# Lab Architecture and Data Flow

## 1. Purpose

This page explains how the lab components relate. A SOC monitoring architecture is not simply a list of tools: it is a pipeline that produces telemetry, transports it, interprets it, presents alerts, and assigns follow-up work.

## 2. Logical topology

```mermaid
flowchart LR
  W[Windows endpoint + Sysmon] --> WA[Wazuh Agent]
  K[Kali Linux endpoint] --> KA[Wazuh Agent]
  K --> S[Suricata IDS]
  WA --> M[Wazuh Manager]
  KA --> M
  S -->|Event file / configured collection path| M
  M --> I[Wazuh Indexer]
  I --> D[Wazuh Dashboard]
  M -->|Qualifying JSON alert| J[Custom Jira Integration]
  J --> API[Jira REST API]
  API --> T[Jira Service Management issue]
  N[Nmap controlled test activity] --> K
```

**Important:** this is a conceptual view of the intended/observed components, not a packet-level network diagram. The precise Suricata-to-Wazuh ingestion mechanism, network interfaces, IP addresses, and any intermediate forwarding configuration must be validated from the actual configuration before adding them to a definitive physical topology.

## 3. Environment inventory

| Component | Known placement | Function |
|---|---|---|
| Windows 11 host | Physical host | Runs VirtualBox and provides the Windows endpoint context |
| Ubuntu VM | Virtual machine | Wazuh manager and dashboard |
| Kali Linux VM | Virtual machine | Wazuh agent, Suricata sensor, controlled Nmap testing, FIM monitored paths |
| Windows endpoint/agent | Windows environment | Endpoint telemetry; Sysmon-related process alert observed in Jira |
| Jira Service Management | Cloud service | Ticket destination for selected Wazuh alerts |

The exact agent IDs, IP addresses, adapter names, network mode and ports are intentionally not hardcoded here because they must match current screenshots/configuration.

## 4. Verified home-lab data flow

The diagram summarizes components confirmed by screenshots and lab notes. It intentionally omits unverified IP addresses and detailed network-mode assumptions.

```mermaid
flowchart LR
  subgraph VM["VirtualBox home lab"]
    WIN["Windows 11 endpoint<br/>Wazuh agent + Sysmon"]
    KALI["Kali Linux endpoint<br/>Wazuh agent + Suricata"]
    UB["Ubuntu VM<br/>Wazuh manager and dashboard"]
  end
  WIN -->|"Endpoint telemetry"| UB
  KALI -->|"Agent telemetry and Suricata events"| UB
  KALI -->|"Controlled Nmap scan traffic"| SUR["Suricata sensor"]
  SUR -->|"EVE JSON output"| KALI
  UB -->|"Selected Wazuh alert JSON"| PY["Custom Python integration"]
  PY -->|"Jira REST API"| JIRA["Jira Service Management<br/>Alert tickets"]
```

**Interpretation note:** Nmap and Suricata were run on the same Kali Linux lab VM, according to the lab notes. This is a logical data-flow summary, not a packet-level network topology.

## 5. What happens to an event?

1. **Generation:** a process starts, a file changes, or network traffic is observed.
2. **Collection:** the endpoint agent or sensor records relevant telemetry.
3. **Transport:** telemetry is forwarded through the configured collection mechanism.
4. **Parsing:** the receiving platform parses fields into a structured event.
5. **Detection:** rules evaluate event fields, frequency, severity and context.
6. **Alerting:** an alert is indexed and made searchable.
7. **Triage:** an analyst checks source, destination, user, host, time, event details and surrounding activity.
8. **Case management:** a qualifying alert may be sent to Jira for ownership, notes, status and follow-up.

## 6. Trust boundaries and security considerations

- Virtual-machine networking determines what traffic is visible and which systems can communicate.
- An IDS can only inspect traffic that reaches its capture interface; switched, encrypted or off-path traffic may not be visible.
- Agent credentials and API tokens are sensitive secrets and must never be placed in public documentation.
- The manager, indexer, dashboard and ticketing integration should be restricted to trusted users and networks.
- Time synchronization matters: mismatched clocks make event correlation and incident timelines unreliable.

## 7. Validation checklist

- [ ] Record current VM names, operating systems and network mode.
- [ ] Record manager and agent identities from the dashboard (redact private IPs if desired).
- [ ] Confirm Windows and Kali agent connectivity.
- [ ] Confirm Suricata is running on the intended Kali interface.
- [ ] Confirm exactly how Suricata events are collected by Wazuh.
- [ ] Confirm Sysmon event channel and Wazuh collection configuration.
- [ ] Confirm FIM monitored paths and scan mode.
- [ ] Confirm Jira integration threshold and safe credential storage.
- [ ] Add a final network diagram based only on verified values.

## 8. Enterprise relevance

The same separation of roles appears in enterprise environments: endpoint agents collect host events, network sensors add traffic context, a SIEM normalizes and correlates data, and case-management software tracks analyst action. Production environments add redundancy, access controls, change management, asset inventory, retention policies, alert tuning, and formal incident-response procedures.
