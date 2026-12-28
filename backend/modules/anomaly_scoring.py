def calculate_risk_score(event):

    score = 0
    reasons = []

    # Unusual login time indicator
    login_hour = event.get("login_hour", 12)

    if login_hour < 6 or login_hour >= 22:
        score += 20
        reasons.append("Unusual login time")

    # Failed authentication indicator
    failed_attempts = event.get("failed_auth_count", 0)

    if failed_attempts >= 5:
        score += 30
        reasons.append("High number of failed authentication attempts")

    elif failed_attempts >= 3:
        score += 20
        reasons.append("Multiple failed authentication attempts")

    elif failed_attempts >= 1:
        score += 10
        reasons.append("Failed authentication attempts detected")

    # Data usage indicator
    data_usage = event.get("data_usage_mb", 0)

    if data_usage >= 2000:
        score += 30
        reasons.append("Very high data usage")

    elif data_usage >= 1000:
        score += 20
        reasons.append("High data usage")

    elif data_usage >= 500:
        score += 10
        reasons.append("Elevated data usage")

    # Session duration indicator
    duration = event.get("session_duration_min", 0)

    if duration >= 180:
        score += 20
        reasons.append("Unusually long session")

    elif duration >= 120:
        score += 10
        reasons.append("Extended session duration")

    # Keep score within 0–100
    score = min(score, 100)

    # Risk category
    if score >= 80:
        risk_level = "CRITICAL"

    elif score >= 60:
        risk_level = "HIGH"

    elif score >= 30:
        risk_level = "MEDIUM"

    else:
        risk_level = "LOW"

    return {
        "risk_score": score,
        "risk_level": risk_level,
        "reasons": reasons
    }


def print_risk_report(result):

    print("\n" + "=" * 40)
    print("NETSENTINEL AI - RISK ASSESSMENT")
    print("=" * 40)

    print(f"Risk Score : {result['risk_score']}/100")
    print(f"Risk Level : {result['risk_level']}")

    print("\nIndicators:")

    if result["reasons"]:
        for reason in result["reasons"]:
            print(f"- {reason}")
    else:
        print("- No unusual indicators detected")

    print("=" * 40)