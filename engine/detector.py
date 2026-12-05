
from engine.risk_engine import calculate_risk
from engine.explainability import generate_explanation
from engine.ml_classifier import predict_message


def analyze_message(message):

    # 1. Validate input
    if not isinstance(message, str) or not message.strip():
        raise ValueError("Please enter a valid message.")

    # 2. Rule-based risk detection
    result = calculate_risk(message)

    # 3. Machine learning prediction
    ml_result = predict_message(message)

    ml_prediction = str(
        ml_result["prediction"]
    ).strip()

    ml_confidence = ml_result["confidence"]

    # 4. Generate explanation
    explanation = generate_explanation(result)

    # 5. Generate safety recommendations
    categories = {
        item["category"]
        for item in result["indicators"]
    }

    recommendations = []

    recommendation_map = {
        "otp_theft":
            "Never share your OTP or password.",

        "urgency":
            "Do not act under pressure. Verify independently.",

        "suspicious_url":
            "Avoid clicking unverified links.",

        "payment_request":
            "Verify payment requests independently.",

        "impersonation":
            "Contact the organization through its official channel.",

        "fake_reward":
            "Do not pay fees to claim unexpected prizes."
    }

    for category, recommendation in recommendation_map.items():

        if category in categories:
            recommendations.append(recommendation)

    # 6. Determine ML prediction category
    prediction_label = ml_prediction.lower()

    if "scam" in prediction_label or "fraud" in prediction_label:
        ml_category = "Scam"

    elif "safe" in prediction_label or "legitimate" in prediction_label:
        ml_category = "Safe"

    else:
        ml_category = "Unknown"

    # 7. Combine rule-based and ML assessments
    rule_classification = result["classification"]
    rule_risk_level = result["risk_level"]

    final_classification = rule_classification
    final_risk_level = rule_risk_level

    if rule_risk_level == "High":

        final_classification = "Potentially Fraudulent"
        final_risk_level = "High"

    elif rule_risk_level == "Medium":

        final_classification = "Suspicious"
        final_risk_level = "Medium"

    elif ml_category == "Scam":

        final_classification = "Suspicious"
        final_risk_level = "Medium"

    elif ml_category == "Safe":

        final_classification = "Safe"
        final_risk_level = "Low"


    # 8. Handle ML and rule-based disagreement

    rule_scam = rule_risk_level in ["Medium", "High"]
    ml_scam = ml_category == "Scam"

    if ml_category == "Unknown":

        agreement = "ML prediction could not be interpreted"

    elif rule_scam == ml_scam:

        agreement = "Agreement"

    else:

        agreement = "Disagreement - Rule-based and ML predictions differ"


    # 9. Add ML-related safety recommendation
    if ml_category == "Scam" and not recommendations:
        recommendations.append(
            "ML model detected a possible scam. Verify the sender independently."
        )

    if final_risk_level == "High":
        recommendations.append(
            "Do not interact until independently verified."
        )

    if not recommendations:
        recommendations.append(
            "Stay alert and verify unexpected requests."
        )

    # 10. Generate unified explanation
    explanation += (
        f" ML model prediction: {ml_prediction} "
        f"with {ml_confidence}% confidence."
    )

    # 11. Return integrated detection result
    return {
        "classification": rule_classification,
        "risk_score": result["risk_score"],
        "risk_level": rule_risk_level,

        "final_classification": final_classification,
        "final_risk_level": final_risk_level,

        "indicators": result["indicators"],
        "explanation": explanation,
        "recommendations": recommendations,

        "ml_prediction": ml_prediction,
        "ml_category": ml_category,
        "ml_confidence": ml_confidence,

        "agreement": agreement
    }
