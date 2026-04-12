from typing import Literal

from pydantic import BaseModel, Field


class RouteDefinition(BaseModel):
    name: str
    channel: Literal["webform", "email", "redirect", "phone"]
    target: str
    notes: str
    tracking_supported: bool = True
    sla: str


class CategoryDefinition(BaseModel):
    slug: str
    label: str
    routes: list[RouteDefinition]


class CouncilPlaybook(BaseModel):
    slug: str
    name: str
    summary: str
    categories: list[CategoryDefinition]


class ReportCreate(BaseModel):
    council_slug: str = "islington"
    category: str
    resident_name: str
    resident_email: str
    resident_address: str
    incident_address: str
    incident_latitude: float
    incident_longitude: float
    description: str = Field(min_length=10, max_length=4000)
    camera_source: Literal["camera_capture"]
    photo_captured_at: str
    photo_data_url: str = Field(min_length=32)
    location_match_meters: int = Field(ge=0, le=5000)


class SpamAssessment(BaseModel):
    blocked: bool
    score: int
    reasons: list[str]


class ReportResponse(BaseModel):
    id: int
    blocked: bool
    status: str
    spam_assessment: SpamAssessment
    route_summary: dict
