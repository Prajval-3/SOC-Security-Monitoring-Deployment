# SOC Security Monitoring & Deployment Lab

> **Portfolio consolidation:** Verified short-form notes for Sysmon, File Integrity Monitoring, Jira ticketing and the Windows CIS assessment have been added to the main [SOC Analyst Home Lab](https://github.com/Prajval-3/SOC-Analyst-Home-Lab). This repository is retained as an archive/reference; it has not been deleted or made private. Sensitive screenshots have not been copied into the main repository until they can be re-inspected.


[![Platform](https://img.shields.io/badge/Platform-Home%20Lab-blue)]() [![Focus](https://img.shields.io/badge/Focus-SOC%20Monitoring-red)]() [![Tools](https://img.shields.io/badge/Tools-Wazuh%20%7C%20Suricata%20%7C%20Sysmon%20%7C%20Jira-informational)]()

A reference repository for a multi-component security monitoring lab. The recruiter-facing short-form project notes are consolidated in the main SOC Analyst Home Lab.

> **Evidence standard:** I have kept the write-ups tied to the lab screenshots and notes. General tool explanations are labelled as background, not as proof that every feature was configured. Selected sanitized screenshots are in `Evidence/`; screenshots that expose account or workspace details are not published.

## Project at a glance

| Component | Security purpose | Lab role / current evidence |
|---|---|---|
| Wazuh | Central endpoint security monitoring, rule analysis and alert search | Manager/dashboard on Ubuntu VM; Windows and Kali agents have been connected |
| Suricata | Network IDS inspection and event generation | Deployed on Kali Linux agent; Suricata-related events were searched in Wazuh |
| Sysmon | Detailed Windows host telemetry | Wazuh agent configuration shows the Sysmon Operational event channel; Sysmon events, including Event ID 1 process creation, are visible in Wazuh Threat Hunting |
| FIM / Syscheck | Detect file and directory changes | Kali agent monitoring produced file add/delete events in Wazuh |
| Nmap | Authorized host/service discovery and controlled test traffic | Used in the lab to generate activity; Suricata-related Wazuh events were observed |
| Jira Service Management | Track alerts as work items | Custom Wazuh integration created a test Jira issue; Wazuh alerts were also visible in Jira |

## Lab environment

- Host: Windows 11
- Virtualization: Oracle VirtualBox
- Virtual machines: Ubuntu (Wazuh manager/dashboard) and Kali Linux (Wazuh agent, Suricata sensor and controlled Nmap activity)
- Additional endpoint: Windows agent / Sysmon telemetry
- Case-management destination: Jira Service Management

The exact network mode, IP addresses, sensor interface, and full agent-to-manager path must be recorded from the final environment screenshots rather than assumed.

## End-to-end monitoring concept

1. Endpoints and sensors produce security telemetry.
2. Wazuh agents collect supported endpoint events and forward them to the Wazuh manager.
3. Suricata inspects traffic visible to its sensor interface and writes event records (commonly EVE JSON when configured).
4. Wazuh decoders and rules interpret incoming supported events and create alerts.
5. An analyst searches, validates, triages, and investigates the alert in the Wazuh dashboard.
6. The custom Jira integration can turn qualifying Wazuh alerts into trackable tickets for assignment and follow-up.

This is a logical workflow. The exact ingestion route for each data source is described in its own section and must be checked against the actual configuration before being treated as a verified deployment detail.

## Repository map

| Path | Contents |
|---|---|
| `01-Wazuh/` | SIEM architecture, manager/agent concepts, event analysis and lab observations |
| `02-Suricata/` | Network IDS theory, sensor workflow, event fields and Wazuh visibility |
| `03-Sysmon/` | Windows telemetry, event interpretation and SIEM investigation |
| `04-FIM/` | Syscheck configuration concepts, file-change detection and validation |
| `05-Nmap/` | Authorized reconnaissance concepts and detection validation |
| `06-Jira/` | Wazuh-to-Jira integration design, API workflow and safe credential handling |
| `Architecture/` | Lab topology and data-flow explanation |
| `Reports/` | Evidence-based validation and investigation write-ups |
| `Evidence/` | Central screenshot repository; all evidence files are stored directly in this folder |

## How to read this portfolio

Start with the architecture, then read each tool's README. Each technical document covers the security problem, internal working, architecture, lab implementation, configuration concepts, commands or query examples, telemetry, detection logic, observed results, enterprise use, SOC L1 workflow, troubleshooting, hardening, limitations and learning outcomes.

Examples are clearly labelled as examples. Replace no example with a claim of completed work unless it matches the actual lab and evidence.

## Practical work vs. technical knowledge

**Observed in this lab (based on available user-provided evidence and prior validation):**
- Wazuh manager/dashboard hosted on Ubuntu; Windows and Kali agents connected.
- Suricata deployed on the Kali Linux agent; Suricata events were queried in Wazuh using `rule.groups:suricata`.
- Wazuh Syscheck events were queried with `rule.groups:syscheck` and `agent.id:002`; observed file additions and deletions included `demo5.txt`, `demo2.txt`, `malware2.sh`, and temporary-file events.
- Wazuh agent configuration for the Sysmon Operational channel was captured; Sysmon events including Event ID 1 process creation were visible in Wazuh Threat Hunting. The Wazuh manager/rules update screenshot showed a successful manager restart and healthy service.
- Wazuh custom integration named `custom-jira` was tested and created Jira issue `OPS-1`; Jira also displayed Wazuh alert tickets, including a Sysmon process-creation event.
- Nmap activity was used as controlled lab traffic and a Suricata signature labelled `NMAP SYN scan detected` was visible in Wazuh Discover.
- Wazuh Security Configuration Assessment displayed the CIS Microsoft Windows 11 Enterprise Benchmark v3.0.0 results. The screenshot showed 123 passed, 349 failed and 10 not applicable checks (26% score); two failed password-policy checks are documented separately. This is a configuration-compliance result, not evidence of compromise.
- Jira evidence includes the `OPS-1` integration test issue, a queue of Wazuh alert tickets, a Sysmon Event ID 1 ticket (rule `100503`, level `10`), and a ticket shown in the In Progress workflow column.

**Not claimed as fully verified yet:** exact network topology/IPs, all Sysmon event-channel and configuration details, the authorship/source of rule ID `100503`, complete rule-tuning coverage, production-grade high availability, and a full end-to-end alert lifecycle with documented analyst closure.

## Evidence highlights

Selected, reviewed screenshots are stored once in [`Evidence/`](Evidence/README.md) and embedded in the relevant technology READMEs. The currently published evidence includes Wazuh agent status and configuration-assessment views, Suricata EVE statistics, Sysmon event-search results, a Wazuh manager update, and FIM configuration. Screenshots containing account names, workspace identifiers, private network addresses, or unrelated personal desktop information have been withheld.

## Safety, privacy and authorization

- Only scan systems for which you have explicit authorization.
- Do not publish API tokens, passwords, private email addresses, tenant secrets, session cookies, or unredacted credential dialogs.
- Use placeholders such as `JIRA_BASE_URL`, `JIRA_USER_EMAIL`, and `JIRA_API_TOKEN` in public examples.
- Do not commit secrets to Git. Rotate any credential that may have been exposed.
- Sanitize screenshots before uploading; check browser bars, URLs, usernames, IPs, tokens, and notification previews. The published evidence set excludes screenshots containing personal account identifiers, private workspace addresses, private lab IP addresses, or unrelated desktop information. No API-token creation dialog or credential-bearing script is included.

## Disclaimer

This is an educational home lab, not a production SOC deployment or a claim of professional operational experience. The purpose is to demonstrate understanding, practical experimentation, evidence-based investigation, and responsible documentation.
