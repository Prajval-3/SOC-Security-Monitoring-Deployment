# Evidence Upload Guide

This folder is reserved for screenshots and sanitized configuration/output samples that support the documentation in this repository.

## Suggested evidence grouping

- `Wazuh/` — manager/dashboard and agent status.
- `Suricata/` — sensor configuration, generated events, and Wazuh search results.
- `Sysmon/` — Sysmon configuration, Windows event evidence, and Wazuh alert details.
- `FIM/` — Syscheck configuration and file-change events.
- `Nmap/` — authorized scan command/output and corresponding detection.
- `Jira/` — integration configuration with secrets hidden, and created Jira work items.

## Before uploading

1. Check every image at full size.
2. Blur or crop API tokens, passwords, authorization headers, email addresses, personal account details, and unrelated desktop content.
3. Do not upload raw secret files, credential stores, private keys, or unredacted configuration containing credentials.
4. Use clear filenames, for example `fim-syscheck-config-redacted.png` or `jira-sysmon-alert-ticket-redacted.png`.
5. Link each screenshot from the relevant component page or report.

Screenshots are evidence of what was visible during the lab. They should not be edited in a way that changes the technical result being represented.
