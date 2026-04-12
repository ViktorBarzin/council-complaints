# Islington Council Research Dossier

## Scope

This dossier backs the initial hardcoded `Islington` playbook used by the app.

## Official Sources Reviewed

- `https://www.islington.gov.uk/recycling-and-rubbish/report-a-problem/report-a-street-cleaning-problem`
- `https://www.islington.gov.uk/recycling-and-rubbish/enforcement/fly-tipping-and-littering`
- `https://www.islington.gov.uk/roads/report-fault-on-roads`
- `https://www.gov.uk/report-flytipping`
- `https://www.gov.uk/report-pothole`

## Routing Summary

### Street cleaning and public-realm cleanliness

- Primary route: `Love Clean Streets`
- Issue examples: litter, dog fouling, fly posting, graffiti, overflowing bins
- Anonymous reporting: yes, via Love Clean Streets web flow
- Tracked reporting: yes, when the resident uses My Islington / trackable flow

### Fly-tipping

- Primary route: `Love Clean Streets`
- Public land removal target mentioned by the borough: `72 hours`
- Separate enforcement context exists if the resident witnessed the offence

### Roads and pavements

- Primary route: Islington road reporting page
- Issue examples: potholes, damaged pavements, blocked drains, flooding
- Exclusion: `TfL red routes` should be redirected away from the borough route

### Street lights

- Borough page states that streetlights are managed by `Enerveo`
- App should route users through the partner-managed path, not the generic borough road path

## Product Implications

- Islington is not a single-form council; issue type determines whether the route stays inside borough infrastructure or is handed to a partner.
- `One council = one playbook` is still valid, but each playbook must encode partner redirects and exclusions explicitly.
- Anonymous routes exist for some categories, but the product still keeps verified-account requirements on the app side for anti-spam and tracking.

## Review Notes

- Recheck this dossier before enabling additional Islington categories beyond the initial environmental and street bundle.
- Re-verify URLs and published SLAs when the council site or partner flows change.
