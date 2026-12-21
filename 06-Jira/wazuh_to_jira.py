#!/usr/bin/env python3
"""Public-safe example of the Wazuh-to-Jira flow shown in the lab screenshots.

This is a sanitized example based on the visible script screenshot. It is not
presented as a byte-for-byte copy of the original lab script.
"""

import json
import os
import sys

import requests


def build_description(alert):
    rule = alert.get("rule", {})
    agent = alert.get("agent", {})

    lines = [
        "Wazuh Security Alert",
        "",
        "Alert Details:",
        f"Rule ID: {rule.get('id', 'N/A')}",
        f"Level: {rule.get('level', 'N/A')}",
        f"Description: {rule.get('description', 'N/A')}",
        f"Timestamp: {alert.get('timestamp', 'N/A')}",
        "",
        "Agent Information:",
        f"Agent Name: {agent.get('name', 'N/A')}",
        f"Agent ID: {agent.get('id', 'N/A')}",
    ]

    if alert.get("full_log"):
        lines.extend(["", "Full Log:", str(alert["full_log"])])
    if alert.get("location"):
        lines.extend(["", f"Location: {alert['location']}"])

    return "\n".join(lines)


def main():
    if len(sys.argv) < 2:
        print("Usage: wazuh_to_jira.py <alert-json-file>")
        return 1

    # Supply credentials and the private Jira endpoint outside source control.
    jira_user = os.environ["JIRA_USER_EMAIL"]
    jira_token = os.environ["JIRA_API_TOKEN"]
    jira_issue_url = os.environ["JIRA_ISSUE_URL"]
    project_key = os.getenv("JIRA_PROJECT_KEY", "OPS")
    issue_type = os.getenv("JIRA_ISSUE_TYPE", "Service request")

    with open(sys.argv[1], "r", encoding="utf-8") as alert_file:
        alert = json.load(alert_file)

    rule = alert.get("rule", {})
    summary = f"Wazuh Alert: {rule.get('description', 'Security event')}"

    payload = {
        "fields": {
            "project": {"key": project_key},
            "summary": summary,
            "description": build_description(alert),
            "issuetype": {"name": issue_type},
        }
    }

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
    }

    response = requests.post(
        jira_issue_url,
        json=payload,
        headers=headers,
        auth=(jira_user, jira_token),
        timeout=20,
    )

    if response.status_code not in (200, 201):
        # Avoid printing the response body because it may contain account data.
        print(f"Jira issue creation failed (HTTP {response.status_code}).")
        return 1

    try:
        issue_key = response.json().get("key", "created")
    except ValueError:
        issue_key = "created"

    print(f"Jira issue {issue_key} created successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
