# Evidence Repository — Screenshot Upload Guide

This is the **one central Evidence folder** for the entire project. Upload every sanitized screenshot and diagram directly into this folder. **Do not create any folders inside Evidence.**

## Folder structure

```text
SOC-Security-Monitoring-Deployment/
└── Evidence/
    ├── README.md
    ├── wazuh-connected-agents.png
    ├── suricata-eve-alert.png
    ├── sysmon-process-creation-event.png
    ├── fim-file-added-event.png
    ├── nmap-scan-output.png
    ├── jira-wazuh-alert-ticket.png
    └── architecture-diagram.png
```

The image names above are examples, not files already uploaded. Keep all screenshot originals directly in `Evidence/`, using clear descriptive filenames.

## Suggested screenshot names

| Technology | Example filename |
|---|---|
| Wazuh | `wazuh-connected-agents.png`, `wazuh-alert-dashboard.png` |
| Suricata | `suricata-service-status.png`, `suricata-eve-alert.png` |
| Sysmon | `sysmon-wazuh-event-channel-config.png`, `sysmon-wazuh-manager-rules-update.png`, `sysmon-wazuh-threat-hunting-events.png` |
| FIM | `fim-monitored-path-config.png`, `fim-file-added-event.png` |
| Nmap | `nmap-scan-output.png`, `nmap-detected-alert.png` |
| Jira | `jira-wazuh-integration-config-redacted.png`, `jira-python-integration-script-redacted.png` |
| Architecture | `architecture-diagram.png` |

## Displaying evidence in technology READMEs

A technology README can display an image stored here by using a relative path. For example:

```markdown
![Connected Wazuh agents](../Evidence/wazuh-connected-agents.png)
```

This embeds the same image; it does not create another copy. The original screenshot stays directly inside this single Evidence folder.

## Security review before upload

Never upload API-token creation dialogs, API tokens, passwords, private keys, session cookies, authorization headers, raw scripts containing real credentials, or private account details. Redact secrets in the image itself before upload. If a real token was exposed, revoke or rotate it.

Review screenshots for personal email addresses, private tenant/account details, and sensitive network information. Keep only details necessary to explain the lab.

## Status

This folder is the upload destination. Add only genuine screenshots from the lab. README image links should be added after the corresponding screenshot has actually been uploaded.
