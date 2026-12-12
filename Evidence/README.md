# Evidence Repository — Screenshot Upload Guide

This is the **single central evidence location** for the project. Keep one evidence folder here and group screenshots by technology. Do not create duplicate evidence folders beside each README.

## Folder structure

```text
Evidence/
├── Wazuh/
├── Suricata/
├── Sysmon/
├── FIM/
├── Nmap/
├── Jira/
└── Architecture/
```

## What belongs where?

| Folder | Evidence to place here |
|---|---|
| `Wazuh/` | Ubuntu manager/dashboard, connected Windows/Kali agents, alert searches |
| `Suricata/` | Kali sensor status/configuration, Suricata logs, matching Wazuh alerts |
| `Sysmon/` | Sysmon service/configuration, Windows Operational event, matching Wazuh/Jira alert |
| `FIM/` | Syscheck configuration, monitored paths, test file changes, Wazuh FIM events |
| `Nmap/` | Authorized scan output and corresponding Suricata/Wazuh detection |
| `Jira/` | Sanitized Jira issue, alert details, safe integration configuration/script excerpt |
| `Architecture/` | Final verified topology diagram, if supplied as an image |

## Naming convention

Use lowercase descriptive names, for example `wazuh-connected-agents.png`, `suricata-eve-alert.png`, `sysmon-process-creation-event.png`, `fim-file-added-event.png`, `nmap-scan-output.png`, and `jira-wazuh-alert-ticket.png`.

## Mandatory security review

Never upload API-token creation dialogs, API tokens, passwords, private keys, session cookies, authorization headers, raw scripts containing real credentials, or private account details. Redact secrets in the image itself before upload. If a real token was exposed, revoke/rotate it.

## How README images work

The original image is stored once in this folder. A technology README can display it with a relative link such as:

```markdown
![Connected Wazuh agents](../Evidence/Wazuh/wazuh-connected-agents.png)
```

This displays the same file; it does not make a duplicate. Each README will show selected high-value images near the relevant explanation, while the Evidence folder retains the full sanitized set.

## Status

These are upload destinations, not proof that images have already been uploaded. Add only genuine screenshots from the lab and update links after upload.