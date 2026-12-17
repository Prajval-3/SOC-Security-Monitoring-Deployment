# 05 — Nmap Controlled Network Discovery and Detection Testing

## 1. Project overview

Nmap was used in the lab to generate controlled network activity. The aim was to understand reconnaissance behavior and validate whether the Suricata/Wazuh monitoring path produced searchable events.

## 2. Introduction

Nmap is a network discovery and security auditing tool. It can identify hosts, probe ports, detect services and gather additional network information. Administrators use it for authorized inventory and exposure validation; attackers may use similar techniques during reconnaissance.

## 3. Problem statement

SOC teams need to recognize network discovery activity because broad or unusual probing may precede exploitation. Controlled scans are also useful for validating whether sensors can observe and alert on expected traffic.

## 4. Technical theory — internal working

- **Host discovery:** determines which systems appear reachable using supported probes.
- **Port scanning:** sends probes to identify port states such as open, closed or filtered.
- **Service/version detection:** sends protocol-specific probes to infer the service and version.
- **OS detection:** uses network-stack response characteristics to estimate an operating system.
- **Timing and scan behavior:** probe rate and scan type affect traffic volume and detection visibility.

A scan result is an observation from a particular network position and time, not a complete inventory. Firewalls, NAT, routing, packet loss and sensor placement affect results.

## 5. Architecture and environment

Nmap activity was generated from the Kali Linux lab environment, where Suricata was also deployed. The Wazuh manager/dashboard was on Ubuntu. The user reported Suricata-related events in Wazuh after the test. Exact source/target addresses and command options must be taken from original screenshots before being stated.

## 6. Deployment and test approach

The lab used Nmap as a controlled source of network activity rather than scanning an external organization. The purpose was to produce observable traffic and review whether the monitoring sensor generated related events. Only systems owned by the user or explicitly authorized for testing should be scanned.

## 7. Configuration and planning concepts

Before a scan, define scope, target ownership, permitted time window, allowed scan intensity and expected impact. Record the test objective and baseline. Avoid scanning public IP ranges, campus networks, employer systems or third-party assets without written permission.

## 8. Commands and queries

Illustrative commands for an authorized lab target:

| Example | Purpose |
|---|---|
| `nmap -sn <authorized-target>` | Host discovery without a conventional port scan |
| `nmap -sV <authorized-target>` | Probe open ports for service/version information |
| `nmap -p <approved-ports> <authorized-target>` | Limit a scan to explicitly approved ports |
| `rule.groups:suricata` | Search Suricata-related alerts in Wazuh |

Replace placeholders only with an authorized lab target. These examples are not a claim about the exact command or target used in the recorded test.

## 9. Network visibility

The scan source, destination, VM network mode, route and sensor interface determine whether Suricata sees the traffic. A sensor on the same VM as the scanner may observe some locally generated traffic depending on capture setup, but this must be validated rather than assumed. A separate sensor on the traffic path is often more representative of enterprise monitoring.

## 10. Log collection and analysis

Network IDS records may show source/destination addresses, ports, protocol, timestamps, flow details and alert signature. Analysts should correlate repeated connection attempts, destination port spread, scan duration and endpoint identity. Do not infer a full attack chain from a single alert.

## 11. Detection logic

IDS signatures may identify known scan patterns or suspicious connection behavior. Detection depends on enabled rules, traffic visibility, thresholds and scan rate. Slow scans, encrypted traffic, packet loss and network segmentation can affect visibility.

## 12. Practical implementation

The user ran Nmap activity from Kali Linux and observed Suricata-related events in Wazuh using `rule.groups:suricata`. The user also reported log activity around a network/IP change after the scan. The exact command, target and sequence should be transcribed from the evidence screenshots, not reconstructed from memory.

## 13. Results and observations

The test produced network activity and Suricata-group events were visible in Wazuh. This supports a basic detection-pipeline validation. It does not establish that all Nmap scan types or all network segments are detected.

## 14. Enterprise applications

Network teams use Nmap for approved asset discovery, service inventory, exposure audits, firewall-rule validation and vulnerability-management preparation. SOC teams may use scan patterns to identify unauthorized discovery, misconfigured automation or an early stage of intrusion.

## 15. Real-world scenarios

- A workstation probes many servers: verify whether it is an approved scanner or an unusual endpoint.
- A server scans multiple ports on a peer: check change tickets, software deployment and possible lateral movement.
- An unknown host probes externally exposed services: correlate perimeter IDS, firewall, DNS and asset inventory.

## 16. SOC Analyst L1 workflow

Identify source and destination; review timestamps, ports and protocol; determine scan breadth and rate; validate whether the source is an approved scanner; correlate endpoint/user activity; check whether any follow-on exploit or authentication events occurred; document and escalate as required.

## 17. Troubleshooting

- **No detection:** verify sensor interface, route, rules and scan target reachability.
- **Scan sees few ports:** review firewall behavior and scan vantage point.
- **Wazuh has no event:** check Suricata local output and the configured ingestion path.
- **Unexpected source address:** review NAT, bridge mode and routing.
- **Excessive alerts:** confirm test scope and tune thresholds without hiding genuine reconnaissance.

## 18. Security and authorization

Use explicit written authorization, a defined target list, low-impact test settings and a maintenance window. Do not use scans to disrupt systems. Keep scan outputs and screenshots sanitized before public upload.

## 19. Limitations and improvements

A scan from the same VM as the sensor may not represent a real network perimeter test. Improvements include a second authorized source VM, documented topology, baseline comparison, timestamp correlation and an evidence-backed record of exact scan options and target scope.

## 20. Learning outcomes

This lab links network reconnaissance concepts to IDS visibility and SIEM investigation. It reinforces that detection depends on network position and that scanning must be authorized and carefully scoped.

## 21. Evidence gallery

### Nmap SYN scan detected by Suricata and surfaced in Wazuh

![Nmap SYN scan detection in Wazuh](../Evidence/nmap-suricata-wazuh-syn-scan-alert.png)

The Wazuh Discover screenshot is filtered by `rule.groups:suricata` and shows the signature **NMAP SYN scan detected**. The event fields identify the Kali Linux agent (ID `002`) and show source/destination details for the lab traffic. The screenshot records the observed detection; it does not establish that every scan type or target would be detected.

**Scope note:** Nmap and Suricata were run on the same Kali Linux lab VM, according to the lab notes. This is a controlled local experiment and is not equivalent to testing a separate network sensor against an independent attacker host.
