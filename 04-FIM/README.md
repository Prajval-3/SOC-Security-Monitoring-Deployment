# 04 — File Integrity Monitoring (FIM)

## Purpose

File Integrity Monitoring detects changes to selected files and directories. In Wazuh, the Syscheck component can monitor configured paths and report file additions, modifications, and deletions. Organizations use FIM to help detect unauthorized changes to sensitive configuration files, application directories, scripts, and other important assets.

## Lab configuration

The Kali Linux agent configuration was edited at:

```text
/var/ossec/etc/ossec.conf
```

The captured configuration shows the Syscheck section enabled (the `disabled` setting is `no`), a frequency of `43200` seconds, scan-on-start enabled, and new-file alerting enabled. The captured monitored paths include a lab FIM directory under the user's Desktop and `/var/www`. Additional paths and ignore entries are visible in the configuration screenshot.

The frequency value of 43200 seconds corresponds to 12 hours. Real-time monitoring was enabled on the shown lab directory configuration. The exact full configuration should be reviewed before reproducing it on another system.

## How FIM works

1. The agent scans configured files/directories and records relevant file attributes or integrity data.
2. Later scans and real-time monitoring detect changes according to the configuration.
3. Syscheck events are sent to the Wazuh manager.
4. The analyst reviews events to determine which file changed, what type of change occurred, and whether it was expected.

## Validation performed

The Wazuh dashboard was filtered using:

```text
rule.groups:syscheck
agent.id:002
```

The dashboard showed 500 hits in the selected time range. Visible examples included file-added events for `demo5.txt`, `demo2.txt`, and `malware2.sh`, plus temporary-file add/delete events. The dashboard descriptions included “File added to the system” and “File deleted.”

These events demonstrate that the configured monitoring generated file-change alerts. The filename alone does not establish that a file is malicious.

## SOC relevance

FIM is useful for monitoring sensitive system directories, web roots, application files, and security configuration. An analyst investigates whether a change was part of an approved deployment or maintenance task, or whether it may indicate unauthorized modification.

## Evidence to attach

Add the sanitized Syscheck configuration screenshot and Wazuh event-table screenshot. Ensure the screenshot does not expose unrelated personal files or sensitive paths.
