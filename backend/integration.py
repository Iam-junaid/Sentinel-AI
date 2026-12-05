
from backend.url_checker import analyze_url
from backend.history import initialize_database, save_scan, get_history


def scan_url(url):
    initialize_database()

    result = analyze_url(url)

    if result["classification"] != "Invalid":
        save_scan(
            result["url"],
            "URL",
            result["classification"],
            result["risk_score"]
        )

    return result


if __name__ == "__main__":
    test_url = "http://example.com/verify-account"

    print("SCAN RESULT:")
    print(scan_url(test_url))

    print("\nSCAN HISTORY:")
    print(get_history())
