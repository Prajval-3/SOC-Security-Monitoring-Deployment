# 02 — Suricata Network Intrusion Detection

## 1. Project overview

Suricata is used in this lab as a network intrusion detection sensor on the Kali Linux agent. Controlled Nmap activity was generated in the lab, and Suricata-related alerts were searched in Wazuh with `rule.groups:suricata`.

## 2. Introduction

Suricata is an open-source network threat detection engine. It can operate as an IDS, IPS or network security monitoring engine depending on deployment mode and configuration. It analyzes packets and flows, identifies protocols, applies detection signatures and emits structured events.

## 3. Problem statement

Endpoint logs show what happened on a host, but do not always explain what network activity was observed. Network detection adds context such as source and destination addresses, ports, protocol, flow direction and signature matches.

## 4. Technical theory — internal working

- **Packet capture:** Suricata receives packets from a configured interface or capture mechanism.
- **Decoding:** link, network and transport headers are interpreted.
- **Flow tracking:** packets are associated with conversations using flow information.
- **Protocol detection:** application protocols may be identified beyond their port number.
- **Detection engine:** signatures and protocol-aware rules inspect traffic and metadata.
- **Outputs:** events can be written in formats such as EVE JSON, depending on configuration.
- **Alert interpretation:** a signature match is an indicator to investigate, not automatic proof of compromise.

IDS mode observes and alerts. IPS/inline modes can block or reject traffic when correctly deployed. A passive lab sensor should not be described as blocking traffic unless inline prevention was actually configured and tested.

## 5. Architecture and environment

Suricata was deployed on the Kali Linux VM, which also had a Wazuh agent. The Wazuh manager/dashboard ran on Ubuntu. Nmap activity was performed from Kali in the lab. The exact interface and the precise Suricata-to-Wazuh event collection route must be verified from configuration before claiming a particular forwarding mechanism.

## 6. Deployment in this lab

The user deployed Suricata on the Kali Linux agent and used Nmap activity to generate network events. Suricata logs were generated and related alerts became searchable in Wazuh. This section documents the detection/monitoring workflow, not an unverified full IPS deployment.

## 7. Configuration concepts

Important configuration areas include capture interface, run mode, HOME_NET definition, rule sources, rule updates, output settings and EVE JSON event types. A correct HOME_NET definition helps rules distinguish internal assets from external addresses. A wrong interface or network definition can cause missed or misleading detections.

## 8. Commands and queries

These are common examples; confirm interface names and installed service names before use.

| Example | Purpose |
|---|---|
| `sudo suricata -T -c /etc/suricata/suricata.yaml` | Test Suricata configuration syntax |
| `sudo systemctl status suricata` | Check service state on systemd-based Linux |
| `sudo tail -f /var/log/suricata/fast.log` | Follow text alert output if enabled |
| `sudo tail -f /var/log/suricata/eve.json` | Follow EVE JSON output if enabled |
| `rule.groups:suricata` | Wazuh dashboard filter used in this lab |

The commands above are operational references, not a claim that every one was executed during the captured test.

## 9. Sensor visibility and event transport

A sensor only detects traffic it can observe. Interface selection, VM network mode, promiscuous-mode support, routing, host-only/bridged/NAT design and traffic direction all affect visibility. For SIEM analysis, the event output must also be collected and parsed through a configured integration path. Validate both sensor-side output and SIEM-side arrival.

## 10. Log collection and analysis

EVE JSON can include event types such as alert, flow, DNS, HTTP, TLS and file information depending on enabled outputs. Analysts should inspect timestamp, event_type, src_ip, src_port, dest_ip, dest_port, proto, alert.signature, alert.category and severity where those fields exist. Avoid assuming all fields appear in every event.

## 11. Detection rules and alerts

Signatures can detect known patterns, protocol anomalies and suspicious behavior. Rule quality depends on correct variables, rule updates, traffic visibility and tuning. False positives may arise from legitimate scanning, vulnerability management, unusual but authorized applications or broad signatures.

## 12. Practical implementation

Suricata ran on the Kali Linux agent. Nmap was used for controlled lab activity, and Suricata-related alerts were searched in Wazuh using `rule.groups:suricata`. The user also observed logs around network/IP changes following the scan. The precise packet sequence, target and interface should be taken from the original evidence before adding more detailed claims.

## 13. Results and observations

The lab generated Suricata logs and corresponding Suricata-group events were visible in Wazuh. This demonstrates a useful monitoring chain: controlled traffic, sensor observation, event generation and SIEM-side search. It does not by itself prove detection of every scan type or successful prevention.

## 14. Enterprise applications

Organizations deploy network IDS sensors at internet boundaries, data-center segments, cloud network taps, critical server VLANs and selected internal segments. They use detections to investigate scanning, command-and-control indicators, suspicious protocol use, exploit attempts and policy violations.

## 15. Real-world scenarios

- A host unexpectedly probes many internal ports: validate the source asset, maintenance schedule and destination scope.
- A server communicates with an unusual external destination: review DNS/TLS context, threat intelligence and endpoint process telemetry.
- An IDS signature fires on an application request: inspect the request context and determine whether it is exploitation, a scanner, or benign application behavior.

## 16. SOC Analyst L1 workflow

Identify the signature and affected sensor; inspect source/destination/protocol; determine whether the activity was authorized; correlate with endpoint and firewall logs; check repeated attempts and asset criticality; preserve relevant event details; then escalate according to severity and playbook.

## 17. Troubleshooting

- **No alerts:** confirm traffic reaches the selected interface, service is running, rules are loaded and output is enabled.
- **No EVE file:** inspect output configuration, permissions and service logs.
- **Alerts locally but not in Wazuh:** verify the configured collection/forwarding path, file permissions, agent log and decoder/rule support.
- **Wrong addresses or direction:** review HOME_NET, interface, routing and VM network mode.
- **Too many alerts:** tune rules carefully against a known baseline; do not suppress without understanding impact.

## 18. Security best practices

Keep rules updated, restrict sensor management access, protect logs, synchronize clocks, monitor sensor health and document blind spots. Use passive monitoring where possible before testing inline blocking. Never scan third-party systems without authorization.

## 19. Limitations and improvements

A single VM sensor sees only traffic available to its interface. Encrypted payloads limit content inspection, and virtual networking can hide traffic paths. Improvements include a verified topology diagram, explicit interface documentation, rule-update records, sample sanitized EVE events and tests from a separate authorized source host.

## 20. Learning outcomes

The lab illustrates the difference between endpoint and network telemetry, the importance of sensor visibility, signature-based detection, event output and SIEM-side investigation.

## 21. Evidence gallery

### Suricata EVE JSON statistics

![Suricata EVE JSON statistics from the Kali Linux agent](../Evidence/suricata-eve-json-statistics.png)

The terminal screenshot shows inspection of `/var/log/suricata/eve.json` and a Suricata statistics event. It demonstrates that EVE JSON output is being written; the statistics record itself is not an IDS detection alert.

### Suricata network events visible in Wazuh

![Suricata network events in Wazuh](../Evidence/suricata-wazuh-network-events.png)

The Wazuh Discover view is filtered with `rule.groups:suricata` and shows nine events in the selected time range, including ICMP-related telemetry. Event counts are specific to this captured time window.

The associated Nmap detection is documented in [the Nmap section](../05-Nmap/README.md).
