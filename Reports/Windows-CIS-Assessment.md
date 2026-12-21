# Windows 11 CIS Assessment — Wazuh

## What I checked

I opened the Wazuh Security Configuration Assessment page for the Windows 11 agent and reviewed the CIS Microsoft Windows 11 Enterprise Benchmark v3.0.0 results.

The screenshot records the scan on **3 December 2026 at 12:43:57**. The dashboard summary showed:

| Result | Count |
|---|---:|
| Passed | 123 |
| Failed | 349 |
| Not applicable | 10 |
| Total checks | 482 |
| Displayed score | 26% |

These numbers describe that scan and may change after configuration updates or another assessment.

## Two failed checks visible in the screenshot

### 1. Check ID 26000 — Password history

**Check title:** Ensure 'Enforce password history' is set to '24 or more password(s)'.

**Observed result:** Failed.

**Recommended action:** Review the Windows password policy and set password history to at least 24 remembered passwords, in line with the benchmark and the organisation's policy. Apply the setting through the approved Group Policy or local security policy process, then run the assessment again.

### 2. Check ID 26002 — Minimum password age

**Check title:** Ensure 'Minimum password age' is set to '1 or more day(s)'.

**Observed result:** Failed.

**Recommended action:** Review the account password policy and set the minimum password age to at least one day, where this matches the organisation's requirements. Apply the change through the approved policy process and rerun the assessment.

The screenshot shows the failed status and the benchmark's expected settings. It does not show the exact current values on the endpoint, so I have not stated what those current values were.

## Another failed check visible

The same screenshot also shows check **26003**, which expects a minimum password length of 14 or more characters. It is marked **Failed**. I have kept the two findings above as the main examples rather than treating every failed check as an investigated issue.

## What this result means

A failed CIS check means the endpoint did not meet that particular benchmark condition at the time of the scan. It is a configuration-compliance finding, not proof that the endpoint was compromised. The next step is to confirm the current policy value, check whether the setting is controlled by domain policy, make an approved change if needed, and rerun the assessment.

## Evidence

The original Wazuh dashboard screenshot is stored at [Evidence/wazuh-windows-cis-assessment-results.png](../Evidence/wazuh-windows-cis-assessment-results.png).

## SOC Analyst L1 relevance

A Level 1 analyst may review configuration-assessment findings, record the affected control and endpoint, confirm whether the result is expected, and pass remediation work to the system or security administrator. The analyst should verify the result after remediation instead of assuming that a recommended setting has already been applied.
