# FIM Validation — Wazuh Syscheck Events

## Objective
Validate that Wazuh Syscheck on the Kali Linux agent reports file-system changes and makes events searchable in the dashboard.

## Environment
- Wazuh manager/dashboard: Ubuntu VM.
- Monitored endpoint: Kali Linux Wazuh agent.
- Agent shown: `Linux1`; dashboard filter used `agent.id:002`.

## Configuration observations
The published configuration screenshot shows Syscheck enabled (`<disabled>no</disabled>`), frequency `43200` seconds (12 hours), scan-on-start enabled, and alert-new-files enabled. The visible monitored paths include `/home/kali/Desktop/fim`, `/var/www`, and `/tmp`; real-time monitoring is shown for these paths. The lab directory and `/tmp` entries also show `check_all="yes"` and `report_changes="yes"`. The separate Wazuh Events view shows `rule.groups:syscheck` events for agent ID `002` (Linux1), including added and deleted files in the selected time range.

## Validation query
```text
rule.groups:syscheck
agent.id:002
```

## Observed results
The selected dashboard time range showed Syscheck events, including additions for `demo5.txt`, `demo2.txt`, and `malware2.sh`, plus temporary-file add/delete activity. The previously viewed result page displayed 500 hits; this is time-range-dependent, not a fixed system metric.

## Analysis
The events indicate that changes in monitored paths were detected and represented in Wazuh. A filename such as `malware2.sh` does not prove malware. An analyst should inspect content/hash, owner, permissions, timestamp, process activity and authorization/change records.

## What this validates
- Syscheck was enabled in the shown configuration.
- The dashboard received searchable Syscheck events for the selected agent.
- File additions and deletions appeared in the event view.

## What it does not validate
- That every filesystem path was monitored.
- That every change was detected in real time.
- That any observed file was malicious.
- That all event types or production-scale performance were tested.

## SOC L1 relevance
A Level 1 analyst can identify unexpected changes, validate approved maintenance, correlate changes with user/process activity and escalate unexplained changes on sensitive systems.

## Evidence
The sanitized Kali agent configuration screenshot is available at [`Evidence/fim-kali-agent-configuration.png`](../Evidence/fim-kali-agent-configuration.png). The file-change dashboard screenshot was withheld because it exposed the local home-folder username.