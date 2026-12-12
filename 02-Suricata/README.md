# 02 — Suricata Network Intrusion Detection

## Purpose

Suricata is an open-source network threat detection engine. In IDS mode it inspects network traffic and generates events when traffic matches detection signatures or protocol/event conditions. Security teams use network IDS telemetry to identify suspicious connections, scans, and other potentially hostile network behavior.

## Lab placement

Suricata was deployed on the Kali Linux agent in this lab. Wazuh was used as the central platform to review Suricata-related events. Do not describe Suricata as running on the Ubuntu Wazuh manager unless later configuration evidence shows that deployment changed.

## How the workflow works

1. Suricata observes traffic on its configured network interface.
2. It analyzes packets and protocol activity using enabled rules and detection logic.
3. It writes event records to its configured logs (commonly EVE JSON when enabled).
4. The configured collection/forwarding path makes relevant events available to Wazuh.
5. The analyst searches Wazuh for Suricata events and reviews the source, destination, signature, timestamp, and event metadata.

The exact interface, logging mode, and forwarding configuration should be documented from the final configuration files rather than assumed.

## Lab validation

The lab used Nmap from Kali Linux as a controlled network-scanning test. Suricata-generated logs and Suricata-related Wazuh events were observed. The Wazuh search filter used was:

```text
rule.groups:suricata
```

A scan or alert is a monitoring signal. Its significance depends on the target, scan pattern, network context, and whether the activity was authorized.

## SOC relevance

A SOC analyst may use network IDS alerts to identify reconnaissance, unusual connection patterns, or policy violations. The analyst should validate the source and destination, identify the asset owner, check whether the activity was approved, and correlate the event with endpoint logs.

## Evidence to attach

Add sanitized screenshots of the Suricata deployment/configuration, relevant Suricata log records, the Nmap test context, and the matching Wazuh event. Redact sensitive addresses where appropriate.
