response_map = {
    "Normal": {
        "severity": "Low",
        "action": "No action required. Continue monitoring."
    },
    "DoS": {
        "severity": "High",
        "action": "Block source IP. Enable rate limiting and firewall rules."
    },
    "Probe": {
        "severity": "Medium",
        "action": "Monitor suspicious IP. Increase logging level."
    },
    "R2L": {
        "severity": "High",
        "action": "Enable MFA. Audit authentication logs."
    },
    "U2R": {
        "severity": "Critical",
        "action": "Revoke compromised privileges. Perform system integrity check."
    }
}

def generate_response(attack_type, anomaly_flag):
    response = response_map.get(attack_type, {
        "severity": "Unknown",
        "action": "Manual investigation required."
    }).copy()

    if anomaly_flag == 1 and attack_type != "Normal":
        response["severity"] = "Critical"

    return response