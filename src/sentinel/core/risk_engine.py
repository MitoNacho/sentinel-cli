from sentinel.models.ip_report import SourceResult


def calculate_risk(sources: list[SourceResult]) -> tuple[int, str]:
    score = 0

    for src in sources:
        if src.status != "ok":
            continue

        if src.source_name == "abuseipdb":
            confidence = src.data.get("confidence_score", 0) or 0
            score += int(confidence / 100 * 50)

        elif src.source_name == "otx":
            pulse_count = src.data.get("pulse_count", 0) or 0
            score += min(pulse_count * 5, 25)

            reputation = src.data.get("reputation", 0) or 0
            score += min(reputation * 5, 25)

    score = min(score, 100)

    if score <= 20:
        level = "low"
    elif score <= 50:
        level = "medium"
    elif score <= 80:
        level = "high"
    else:
        level = "critical"

    return score, level
