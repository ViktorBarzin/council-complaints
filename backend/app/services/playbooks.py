from app.schemas import CategoryDefinition, CouncilPlaybook, RouteDefinition


ISLINGTON_PLAYBOOK = CouncilPlaybook(
    slug="islington",
    name="Islington Council",
    summary="Hardcoded reporting routes for Islington environmental and street issues.",
    categories=[
        CategoryDefinition(
            slug="street-cleaning",
            label="Street cleaning",
            routes=[
                RouteDefinition(
                    name="Love Clean Streets",
                    channel="webform",
                    target="https://www.islington.gov.uk/recycling-and-rubbish/report-a-problem/report-a-street-cleaning-problem",
                    notes="Use Love Clean Streets for litter, bins, dog fouling, fly posting, and similar public-realm issues.",
                    sla="Fly-tipping public land within 24h, most graffiti within 5 working days.",
                )
            ],
        ),
        CategoryDefinition(
            slug="fly-tipping",
            label="Fly-tipping",
            routes=[
                RouteDefinition(
                    name="Love Clean Streets",
                    channel="webform",
                    target="https://www.islington.gov.uk/recycling-and-rubbish/enforcement/fly-tipping-and-littering",
                    notes="Anonymous reporting is available through the web route; tracked reporting requires a My Islington account.",
                    sla="Public-land fly-tipping removal target within 72h.",
                )
            ],
        ),
        CategoryDefinition(
            slug="roads-and-pavements",
            label="Roads and pavements",
            routes=[
                RouteDefinition(
                    name="Islington roads report",
                    channel="webform",
                    target="https://www.islington.gov.uk/roads/report-fault-on-roads",
                    notes="Use for potholes, damaged pavements, blocked drains, and non-red-route road defects.",
                    sla="Depends on category and highway inspection priority.",
                ),
                RouteDefinition(
                    name="TfL for red routes",
                    channel="redirect",
                    target="https://tfl.gov.uk/help-and-contact/report-roadworks-street-faults-or-obstructions",
                    notes="Boundary and red-route issues belong to TfL, not Islington.",
                    tracking_supported=False,
                    sla="External to borough workflow.",
                ),
            ],
        ),
        CategoryDefinition(
            slug="street-lights",
            label="Street lights",
            routes=[
                RouteDefinition(
                    name="Enerveo",
                    channel="redirect",
                    target="https://www.islington.gov.uk/roads/report-fault-on-roads",
                    notes="Streetlight faults are managed by Enerveo and need partner routing.",
                    tracking_supported=False,
                    sla="Partner-managed SLA.",
                )
            ],
        ),
    ],
)

PLAYBOOKS = {
    ISLINGTON_PLAYBOOK.slug: ISLINGTON_PLAYBOOK,
}


def list_playbooks() -> list[CouncilPlaybook]:
    return list(PLAYBOOKS.values())


def get_playbook(slug: str) -> CouncilPlaybook:
    return PLAYBOOKS[slug]
