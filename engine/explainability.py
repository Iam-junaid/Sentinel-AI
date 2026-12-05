
def generate_explanation(result):
    """Generate clear, category-specific scam detection explanations."""

    indicators = result.get("indicators", [])

    if not indicators:
        return (
            "No known suspicious patterns were detected. "
            "This does not guarantee that the message is safe."
        )

    explanations = {
        "otp_theft":
            "Requests sensitive OTP or password information.",

        "urgency":
            "Uses urgent language or pressure to influence the recipient.",

        "payment_request":
            "Contains a request for money, fees or payments.",

        "suspicious_url":
            "Contains a URL that requires independent verification.",

        "impersonation":
            "Uses language associated with possible banking or "
            "institutional impersonation.",

        "fake_reward":
            "Contains language commonly associated with "
            "prize or lottery scams."
    }

    reasons = []
    seen = set()

    for indicator in indicators:

        category = indicator.get("category", "unknown")
        phrase = indicator.get("phrase", "unknown indicator")

        # Prevent duplicate explanations
        unique_key = (category, phrase.lower())

        if unique_key in seen:
            continue

        seen.add(unique_key)

        reason = explanations.get(
            category,
            "Contains a potentially suspicious indicator."
        )

        reasons.append(
            f"Detected '{phrase}' ({category.replace('_', ' ')}): "
            f"{reason}"
        )

    return " ".join(reasons)
