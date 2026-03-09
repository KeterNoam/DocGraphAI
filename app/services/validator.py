import json


def validate_invoice(data):

    with open("playbook_rules.json") as f:
        rules = json.load(f)

    required = rules["required_fields"]

    missing = []

    for field in required:

        if field not in data or data[field] == "":
            missing.append(field)

    if missing:
        status = "REJECTED"
    else:
        status = "APPROVED"

    return {
        "status": status,
        "missing_fields": missing
    }