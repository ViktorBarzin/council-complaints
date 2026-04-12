from datetime import UTC, datetime

from app.schemas import ReportCreate, SpamAssessment


def assess_report(report: ReportCreate) -> SpamAssessment:
    reasons: list[str] = []
    score = 0

    if report.camera_source != "camera_capture":
        reasons.append("Evidence must be captured through the in-app camera flow.")
        score += 100

    try:
        captured_at = datetime.fromisoformat(report.photo_captured_at.replace("Z", "+00:00"))
        age_hours = (datetime.now(UTC) - captured_at).total_seconds() / 3600
        if age_hours > 24:
            reasons.append("Photo capture timestamp is too old for trusted submission.")
            score += 40
    except ValueError:
        reasons.append("Photo capture timestamp is invalid.")
        score += 60

    if report.location_match_meters > 150:
        reasons.append("Photo and incident location do not align closely enough.")
        score += 60

    if len(report.description.split()) < 5:
        reasons.append("Description is too short to trust automatically.")
        score += 25

    blocked = score >= 60
    if blocked and not reasons:
        reasons.append("Report blocked by spam policy.")

    return SpamAssessment(blocked=blocked, score=score, reasons=reasons)
