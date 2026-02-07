def validate(data):
    errors = []

    if data["TotalOwnFunds"] != data["CET1"] + data["AT1"] + data["Tier2"]:
        errors.append("Total Own Funds mismatch")

    return errors
