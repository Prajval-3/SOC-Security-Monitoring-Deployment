# Suricata and Nmap Detection Validation

## Objective

Record the observed lab evidence that Suricata network telemetry was collected by the Kali Linux Wazuh agent and that a scan-related Suricata alert was searchable in Wazuh.

## Lab context

- Wazuh manager/dashboard: Ubuntu VM.
- Wazuh agent and Suricata sensor: Kali Linux VM (agent ID `002`, displayed as `Linux1`).
- Nmap activity: performed from the same Kali Linux VM, according to the user's lab notes.
- SIEM query shown in the evidence: `rule.groups:suricata`.

## Observed evidence

The Wazuh Discover screenshot shows a Suricata event with the signature **NMAP SYN scan detected**. The visible event fields include:

| Field | Observed value |
|---|---|
| Agent name | `Linux1` |
| Agent ID | `002` |
| Manager name | `ubuntu` |
| Rule group filter | `suricata` |
| Alert severity | `3` |
| Event signature | `NMAP SYN scan detected` |
| Protocol | TCP |
| Source address | `192.168.0.103` (private lab address) |
| Destination address | `192.168.0.102` (private lab address) |
| Source port | `35426` |
| Destination port | `1082` |
| Visible event timestamp | `2026-12-04 20:03:59.592` |

A separate Wazuh Discover view filtered with `rule.groups:suricata` showed nine events in its selected time range, including ICMP-related telemetry. A Kali terminal screenshot showed inspection of `/var/log/suricata/eve.json` and a Suricata statistics record.

## Interpretation

The retained screenshots support that Suricata produced EVE JSON telemetry, that Suricata-related events reached the Wazuh search interface, and that a signature labelled Nmap SYN scan was present in the indexed event data.

## Limitations

- The exact Nmap command line and intended target were not legible/confirmed in the retained evidence; they are not reconstructed here.
- Nmap and Suricata were running on the same Kali Linux VM. This does not represent a separate network sensor observing an independent attacker host.
- A single alert does not prove detection of all scan types or all network paths.
- The event's `allowed` action field means the observed traffic was not shown as blocked by this event.

## SOC Analyst L1 relevance

An analyst should validate whether the scan was authorized, identify the source and destination assets, correlate timestamps with endpoint and firewall telemetry, assess scan scope and follow-on activity, and document the result. An IDS alert is an investigative lead, not by itself proof of malicious intent.

## Evidence

- [Nmap SYN scan detection in Wazuh](../Evidence/nmap-suricata-wazuh-syn-scan-alert.png)
- [Suricata-related network events in Wazuh](../Evidence/suricata-wazuh-network-events.png)
- [Suricata EVE JSON statistics](../Evidence/suricata-eve-json-statistics.png)
