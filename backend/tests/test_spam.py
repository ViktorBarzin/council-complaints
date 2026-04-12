from app.schemas import ReportCreate
from app.services.spam import assess_report


def test_blocks_large_location_mismatch() -> None:
    report = ReportCreate(
        category="fly-tipping",
        resident_name="Test Resident",
        resident_email="resident@example.com",
        resident_address="1 Upper Street, London",
        incident_address="2 Upper Street, London",
        incident_latitude=51.5362,
        incident_longitude=-0.1035,
        description="There is a large pile of dumped rubbish blocking the pavement.",
        camera_source="camera_capture",
        photo_captured_at="2026-04-12T12:00:00Z",
        location_match_meters=250,
    )

    assessment = assess_report(report)

    assert assessment.blocked is True
    assert assessment.score >= 60
