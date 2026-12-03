# Contributing to Open Health Co-op

A health cooperative is a living socio-economic organism, not just a legal contract or a software script. We welcome Pull Requests and Issue discussions across disciplines:

## Who We Need
* **Healthcare & Cooperative Attorneys:** Add state-by-state or country-specific regulatory overlays in `jurisdictions/` (e.g., Direct Primary Care safe harbors, Corporate Practice of Medicine rules, cooperative tax statutes).
* **Historians & Political Economists:** Expand `research/historical-precedents.md` with primary citations on mutual aid lodges, medieval civic guilds, and regulatory capture case studies.
* **Anthropologists & Sociologists:** Design governance protocols that prevent oligarchy, meeting fatigue, and insular exclusion.
* **Behavioral Psychologists:** Refine onboarding, nutrition coaching, and Health Corps mentorship around intrinsic motivation and mutual reciprocity.
* **Clinicians, Registered Dietitians & Outcomes Researchers:** Contribute open-source preventative protocols and biomarker tracking schemas in `operations/`.
* **Actuaries & Systems Engineers:** Stress-test `economics/actuarial-model.py` against adverse selection, inflation, and catastrophic claim spikes.

## Pull Request Guidelines
1. **Declarative Parameters Over Hardcoded Numbers:** Reference `config/coop-parameters.yaml` whenever introducing financial or operational thresholds.
2. **Distinguish Primary vs. Secondary Sources:** In `research/`, cite original statutes, charters, or peer-reviewed studies alongside architectural takeaways.
3. **Jurisdictional Isolation:** Keep country- or state-specific statutory citations inside `jurisdictions/<country-state>/` so the core templates remain portable.
