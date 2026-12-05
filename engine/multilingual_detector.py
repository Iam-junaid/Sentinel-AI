
import re


# Supported scam-related phrases and their English equivalents.
# This is a limited phrase-based system, not a general translator.

PHRASE_MAP = {
    # Kanglish (Kannada written using English letters)
    "nimma bank account block agutte": (
        "your bank account will be blocked", "Kannada"
    ),
    "otp share madi": ("share your otp", "Kannada"),
    "nimma otp heli": ("share your otp", "Kannada"),
    "link click madi": ("click the link", "Kannada"),
    "money transfer madi": ("transfer money", "Kannada"),
    "nimma kyc expire agide": ("your kyc has expired", "Kannada"),

    # Hinglish (Hindi written using English letters)
    "aapka bank account band ho jayega": (
        "your bank account will be blocked", "Hindi"
    ),
    "apna otp share karein": ("share your otp", "Hindi"),
    "otp bataiye": ("share your otp", "Hindi"),
    "link par click karein": ("click the link", "Hindi"),
    "paise transfer karein": ("transfer money", "Hindi"),
    "kyc update karein": ("update kyc", "Hindi"),

    # Hindi written in Devanagari
    "आपका बैंक अकाउंट बंद हो जाएगा": (
        "your bank account will be blocked", "Hindi"
    ),
    "अपना ओटीपी शेयर करें": ("share your otp", "Hindi"),
    "लिंक पर क्लिक करें": ("click the link", "Hindi"),
    "पैसे ट्रांसफर करें": ("transfer money", "Hindi"),

    # Kannada written in Kannada script
    "ನಿಮ್ಮ ಬ್ಯಾಂಕ್ ಖಾತೆ ಬ್ಲಾಕ್ ಆಗುತ್ತದೆ": (
        "your bank account will be blocked", "Kannada"
    ),
    "ಒಟಿಪಿ ಹಂಚಿಕೊಳ್ಳಿ": ("share your otp", "Kannada"),
    "ಲಿಂಕ್ ಕ್ಲಿಕ್ ಮಾಡಿ": ("click the link", "Kannada"),
    "ಹಣ ವರ್ಗಾಯಿಸಿ": ("transfer money", "Kannada"),
}


def normalize_multilingual_message(message):
    """
    Converts supported Hindi, Kannada, Hinglish and Kanglish
    scam-related phrases into English equivalents.

    Returns a dictionary containing normalized text,
    detected language and matched phrases.
    """

    if not isinstance(message, str) or not message.strip():
        raise ValueError("Message must be a non-empty string.")

    normalized = message.lower().strip()
    matched_phrases = []
    detected_languages = set()

    # Match longer phrases first.
    sorted_phrases = sorted(
        PHRASE_MAP.keys(),
        key=len,
        reverse=True
    )

    for phrase in sorted_phrases:
        if phrase.lower() in normalized:
            english_phrase, language = PHRASE_MAP[phrase]

            normalized = re.sub(
                re.escape(phrase.lower()),
                english_phrase,
                normalized,
                flags=re.IGNORECASE
            )

            matched_phrases.append({
                "original": phrase,
                "normalized": english_phrase,
                "language": language
            })

            detected_languages.add(language)

    if len(detected_languages) == 2:
        detected_language = "Mixed Hindi-Kannada"
    elif detected_languages:
        detected_language = next(iter(detected_languages))
    else:
        detected_language = "English or Unsupported Language"

    return {
        "original_message": message,
        "normalized_message": normalized,
        "detected_language": detected_language,
        "matched_phrases": matched_phrases,
        "translation_method": "Phrase-based normalization"
    }

def analyze_multilingual_message(message):
    """
    Normalizes supported multilingual phrases and passes
    the normalized message to the existing scam detector.
    """

    from engine.detector import analyze_message

    language_result = normalize_multilingual_message(message)

    normalized_message = language_result["normalized_message"]

    detection_result = analyze_message(normalized_message)

    return {
        "original_message": message,
        "normalized_message": normalized_message,
        "detected_language": language_result["detected_language"],
        "matched_phrases": language_result["matched_phrases"],
        "translation_method": language_result["translation_method"],
        "detection_result": detection_result
    }
