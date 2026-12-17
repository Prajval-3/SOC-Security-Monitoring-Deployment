# Evidence Repository

All published evidence screenshots are stored directly in this single folder. There are no subfolders. Technology READMEs refer to these same files; images are not duplicated.

## Public evidence inventory

| Area | Published files |
|---|---|
| Wazuh | `wazuh-two-active-agents-alert-overview.png`, `wazuh-windows-cis-assessment-results.png` |
| Suricata | `suricata-eve-json-statistics.png` |
| Sysmon | `sysmon-wazuh-manager-rules-update.png`, `sysmon-wazuh-threat-hunting-events.png` |
| FIM | `fim-kali-agent-configuration.png` |
| Nmap | Detection documented in the validation report; screenshot withheld because it displayed private lab IP addresses |
| Jira | Integration and ticket workflow documented in text; screenshots withheld because they displayed account and private workspace identifiers |

## Privacy review

Screenshots containing personal names, private Atlassian workspace identifiers, private lab IP addresses, local home-folder usernames, or unrelated personal desktop information have been removed from the public evidence set. The API-token creation dialog and credential-bearing script are not published.

The remaining screenshots are intended to demonstrate lab configuration, platform status, and event visibility without publishing those removed identifiers. Before adding further evidence, review browser address bars, usernames, email addresses, IP addresses, tokens, passwords, cookies, and notification previews.

## Displaying evidence

Technology documentation references the original image with a relative link such as:

```markdown
![Wazuh agent overview](../Evidence/wazuh-two-active-agents-alert-overview.png)
```

## Security maintenance

Never commit credentials. If a credential may have been exposed, revoke or rotate it immediately.
