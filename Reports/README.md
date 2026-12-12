# Investigation and Validation Reports

Reports convert an alert or screenshot into a repeatable technical record. Each report should state objective, authorized scope, environment, exact action, observed evidence, interpretation, limitations and next steps.

## Available reports

- [FIM validation](FIM-validation.md) — observed Syscheck file-change events on the Kali Linux agent.
- [Jira integration validation](Jira-integration-validation.md) — custom Wazuh integration and confirmed test issue creation.

## Planned report

- Suricata/Nmap detection validation — add after reviewing the exact scan screenshot, target scope, timestamp and matching Suricata/Wazuh event. Do not reconstruct command details from memory.

## Report quality standard

Separate observed facts from interpretation. Include exact timestamps and commands only when visible in retained evidence. Redact credentials and unnecessary personal/network details. Explain what the result proves and what it does not prove.