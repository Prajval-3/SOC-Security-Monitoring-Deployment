# 05 — Nmap Controlled Network Testing

## Purpose

Nmap is a network discovery and security auditing tool. It can identify reachable hosts and enumerate exposed services and ports. In a SOC lab, a controlled scan can be used to generate recognizable network activity and test whether monitoring sensors and SIEM ingestion are working.

## Lab use

Nmap was run from the Kali Linux VM as part of the network-monitoring exercises. The lab included testing traffic involving the other virtual machines. The Suricata deployment and Wazuh event review are documented in [Suricata NIDS](../02-Suricata/README.md).

The exact target address, scan options, command output, and matching alert details must be transcribed from the original terminal and event screenshots. They are intentionally not guessed here.

## Safe validation approach

- Scan only lab systems that you own or are explicitly authorized to test.
- Record the source machine, target machine, time, and exact command.
- Check whether Suricata generated an event.
- Search Wazuh for the corresponding event and compare timestamps and source/destination details.
- Record whether detection occurred and any limitations.

## SOC relevance

Network discovery can be legitimate administration or authorized testing, but unexpected scanning may indicate reconnaissance. Analysts should establish authorization and asset context before escalating.

## Evidence to attach

Add the exact Nmap command/output and the matching Suricata/Wazuh event after sanitizing addresses that should not be public.
