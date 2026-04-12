from datetime import UTC, datetime, timedelta

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_session
from app.models import Report
from app.schemas import ReportCreate, ReportResponse, SpamAssessment
from app.services.evidence import store_photo
from app.services.playbooks import get_playbook, list_playbooks
from app.services.spam import assess_report

router = APIRouter()


@router.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/councils")
async def councils() -> dict[str, list[dict[str, str]]]:
    return {
        "councils": [
            {"slug": playbook.slug, "name": playbook.name, "summary": playbook.summary}
            for playbook in list_playbooks()
        ]
    }


@router.get("/councils/{slug}")
async def council_detail(slug: str):
    try:
        return get_playbook(slug)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Council not found") from exc


@router.post("/reports", response_model=ReportResponse, status_code=201)
async def create_report(report: ReportCreate, session: AsyncSession = Depends(get_session)) -> ReportResponse:
    try:
        playbook = get_playbook(report.council_slug)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Council not supported") from exc

    category = next((item for item in playbook.categories if item.slug == report.category), None)
    if category is None:
        raise HTTPException(status_code=400, detail="Category not supported for this council")

    photo_sha256, photo_path = store_photo(report.photo_data_url)
    spam = assess_report(report)

    duplicate_cutoff = datetime.now(UTC) - timedelta(days=7)
    duplicate_query = await session.execute(
        select(Report).where(
            Report.photo_sha256 == photo_sha256,
            Report.created_at >= duplicate_cutoff,
        )
    )
    if duplicate_query.scalars().first():
        spam = SpamAssessment(
            blocked=True,
            score=max(spam.score, 90),
            reasons=[*spam.reasons, "This photo already exists in a recent report."],
        )

    route_summary = {
        "council": playbook.name,
        "category": category.label,
        "primary_route": category.routes[0].model_dump(),
        "all_routes": [route.model_dump() for route in category.routes],
    }

    db_report = Report(
        council_slug=report.council_slug,
        category=report.category,
        resident_name=report.resident_name,
        resident_email=report.resident_email,
        resident_address=report.resident_address,
        incident_address=report.incident_address,
        incident_latitude=report.incident_latitude,
        incident_longitude=report.incident_longitude,
        description=report.description,
        camera_source=report.camera_source,
        photo_captured_at=report.photo_captured_at,
        photo_sha256=photo_sha256,
        photo_path=photo_path,
        location_match_meters=report.location_match_meters,
        is_blocked=spam.blocked,
        spam_score=spam.score,
        spam_reasons=spam.reasons,
        route_summary=route_summary,
    )
    session.add(db_report)
    await session.commit()
    await session.refresh(db_report)

    return ReportResponse(
        id=db_report.id,
        blocked=spam.blocked,
        status="blocked" if spam.blocked else "accepted_for_review",
        spam_assessment=SpamAssessment(**spam.model_dump()),
        route_summary=route_summary,
    )


@router.get("/reports")
async def list_reports(session: AsyncSession = Depends(get_session)) -> dict[str, list[dict]]:
    rows = await session.execute(select(Report).order_by(Report.created_at.desc()).limit(20))
    reports = rows.scalars().all()
    return {
        "reports": [
            {
                "id": report.id,
                "category": report.category,
                "resident_name": report.resident_name,
                "blocked": report.is_blocked,
                "spam_score": report.spam_score,
                "spam_reasons": report.spam_reasons,
                "photo_sha256": report.photo_sha256,
                "route_summary": report.route_summary,
                "created_at": report.created_at.isoformat(),
            }
            for report in reports
        ]
    }
