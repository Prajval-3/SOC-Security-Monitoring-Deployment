# Investigation and Validation Reports

Reports convert an alert or screenshot into a repeatable technical record. Each report should state objective, authorized scope, environment, exact action, observed evidence, interpretation, limitations and next steps.

## Available reports

- [FIM validation](FIM-validation.md) — observed Syscheck file-change events on the Kali Linux agent.
- [Jira integration validation](Jira-integration-validation.md) — custom Wazuh integration and confirmed test issue creation.
- [Suricata/Nmap detection validation](Suricata-Nmap-detection-validation.md) — observed Nmap SYN-scan signature in Suricata events indexed in Wazuh.
- [Windows CIS assessment](Windows-CIS-Assessment.md) — two failed password-policy checks recorded from the Wazuh Windows 11 CIS assessment screenshot.

## Report quality standard

Separate observed facts from interpretation. Include exact timestamps and commands only when visible in retained evidence. Redact credentials and unnecessary personal/network details. Explain what the result proves and what it does not prove.