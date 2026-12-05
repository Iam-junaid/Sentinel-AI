
from engine.multilingual_detector import analyze_multilingual_message
from engine.emergency_response import get_emergency_response


def analyze_sentinel_message(message, incident_type=None):
    """
    Main SENTINEL AI backend interface.

    1. Normalizes supported multilingual messages.
    2. Performs scam detection.
    3. Optionally provides emergency response guidance.
    """

    if not isinstance(message, str) or not message.strip():
        raise ValueError("Message must be a non-empty string.")

    # Analyze the message using multilingual processing
    analysis = analyze_multilingual_message(message)

    result = {
        "success": True,
        "message_analysis": analysis
    }

    # Emergency guidance is optional
    if incident_type is not None:
        emergency = get_emergency_response(incident_type)
        result["emergency_response"] = emergency
    else:
        result["emergency_response"] = None

    return result
