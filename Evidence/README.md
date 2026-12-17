# Evidence Repository

All original evidence screenshots are stored directly in this single folder. There are no subfolders. Technology READMEs embed these same files using relative links; images are not duplicated.

## Evidence inventory

| Area | Files |
|---|---|
| Wazuh | `wazuh-two-active-agents-alert-overview.png`, `wazuh-windows-cis-assessment-results.png` |
| Suricata | `suricata-eve-json-statistics.png`, `suricata-wazuh-network-events.png` |
| Sysmon | `sysmon-wazuh-event-channel-config.png`, `sysmon-wazuh-manager-rules-update.png`, `sysmon-wazuh-threat-hunting-events.png` |
| FIM | `fim-kali-agent-configuration.png`, `fim-wazuh-file-change-alerts.png` |
| Nmap | `nmap-suricata-wazuh-syn-scan-alert.png` |
| Jira | `jira-wazuh-integration-config-redacted.png`, `jira-test-issue-OPS-1.png`, `jira-wazuh-alert-ticket-queue.png`, `jira-sysmon-event1-ticket-details.png`, `jira-ticket-status-workflow.png` |

## Review notes

- The screenshots are genuine lab evidence copied from the user's integration repository.
- Private RFC1918 addresses are visible in some network-event screenshots; these are lab-network addresses, not public routable addresses.
- The user's own name is visible in Jira reporter fields and is retained as attribution at the user's direction.
- The Atlassian workspace hostname is visible in some Jira ticket screenshots. It is a workspace identifier, not an API credential; the user authorized these original screenshots to be transferred as-is. It can be obscured in a later image-editing pass if preferred.
- No API-token creation dialog or credential-bearing Python script is included in the current evidence set.
- The Windows endpoint hostname shown in inventory evidence is the user's own lab machine, as confirmed by the user. The screenshot with a hardware serial number is not included.

## Displaying evidence

Technology documentation embeds the original image with a relative link such as:

```markdown
![Wazuh alert overview](../Evidence/wazuh-two-active-agents-alert-overview.png)
```

## Security maintenance

Before adding further screenshots, review browser address bars, usernames, email addresses, IP addresses, tokens, passwords, cookies, and notification previews. Never commit credentials. If a credential was exposed, revoke or rotate it immediately.
