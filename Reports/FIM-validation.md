# FIM Validation — Syscheck Events in Wazuh

## Objective

Validate that Wazuh File Integrity Monitoring (Syscheck) on the Kali Linux agent detects file-system changes in configured paths and makes those events searchable in the Wazuh dashboard.

## Environment and configuration evidence

- Agent displayed in the Wazuh dashboard: `Linux1`.
- Agent ID shown in the dashboard filter: `002`.
- Configuration file edited on the Kali Linux agent: `/var/ossec/etc/ossec.conf`.
- Syscheck was enabled (`<disabled>no</disabled>)).
- Scan frequency shown: `43200` seconds (12 hours).
- Scan-on-start and new-file alerting were enabled in the captured configuration.
- The captured monitored directories included a lab FIM folder under the user's Desktop and `/var/www`.

## Dashboard filter

The dashboard was filtered with:

```text
rule.groups:syscheck
agent.id:002
```

The captured dashboard showed 500 hits in the selected Last 24 hours view.

## Observed events

Visible rows included events described as “File added to the system” for:

- `/home/prajval/Desktop/fim/demo5.txt`
- `/home/prajval/Desktop/fim/demo2.txt`
- `/home/prajval/Desktop/fim/malware2.sh`

The table also showed temporary-file add/delete events. The event types included `added` and `deleted`, with corresponding Syscheck rule IDs visible in the dashboard.

## Analysis

The observed add/delete records indicate that Syscheck generated file-integrity events for the monitored Linux agent and that those events were searchable in Wazuh. This validates the basic collection and visibility path for the demonstrated tests.

A filename such as `malware2.sh` does not, by itself, prove that the file is malicious. An analyst would inspect the file contents, hash, owner, permissions, creation time, process/user context, and whether the change was expected.

## SOC application

In a production environment, FIM can help identify unexpected changes to critical configuration files, web content, application binaries, and system directories. A SOC analyst checks whether the change maps to an approved change request or deployment. Unexpected changes should be correlated with authentication, process, and endpoint telemetry.

## Limitations

- The screenshot demonstrates events, not a full audit of every configured path.
- The exact full Syscheck configuration and all ignore rules should be retained as sanitized evidence.
- The captured 500-hit count reflects the dashboard's selected time range and filter at that moment; it is not a permanent total.

## Evidence

Add the redacted configuration and dashboard screenshots under `Evidence/FIM/` and link them here.
