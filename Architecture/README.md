# Lab Architecture

## Environment

The lab is documented from the evidence collected so far:

| Component | Role | Placement |
|---|---|---|
| Wazuh manager and dashboard | Central collection, analysis, and alert review | Ubuntu VM |
| Wazuh agent | Endpoint telemetry collection | Kali Linux VM |
| Suricata | Network intrusion detection sensor | Kali Linux VM |
| Wazuh agent / Windows telemetry | Windows endpoint monitoring | Windows 11 endpoint |
| Sysmon | Detailed Windows event generation | Windows endpoint |
| Jira Service Management | Alert tracking and response workflow | Cloud service |

## Logical event flow

```text
Kali Linux
  ├── Wazuh agent
  ├── Suricata network events
  ├── FIM (syscheck) events
  └── Controlled Nmap test traffic
           │
           ▼
     Wazuh manager
       (Ubuntu)
           ▲
           │
Windows endpoint
  ├── Sysmon events
  └── Wazuh agent
           │
           ▼
    Wazuh rules / alerts
           │
           ▼
 Wazuh custom Jira integration
           │
           ▼
 Jira Service Management work items
```

This is a logical overview, not a packet-level network diagram. The exact direction of monitored traffic, interface selection, IP addresses, VM network mode, and any NAT/bridge details must be confirmed from the actual VirtualBox and service configurations before being represented as fixed facts.

## Why this design is useful

A SOC commonly combines endpoint telemetry, network detections, centralized event analysis, and a ticketing or case-management system. Separating the components makes it possible to investigate which source generated an event and how it reached the analyst's queue.

## Verification still required

- Confirm the final VirtualBox network mode and interfaces.
- Record sanitized IP/hostname details only where useful.
- Confirm the exact Windows agent and Sysmon event collection configuration.
- Confirm the precise Suricata log input and forwarding mechanism.
