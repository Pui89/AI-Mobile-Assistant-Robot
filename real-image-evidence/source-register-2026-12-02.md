# Real-image source register — AI NOMAD

Checked 2026-12-02. Candidate only; no image downloaded or accepted.

## Road Traversing Knowledge
- Source: https://data.mendeley.com/datasets/hssswvmjwf
- DOI: https://doi.org/10.17632/hssswvmjwf.1
- Creators: Thiago Rateke, Aldo von Wangenheim, Rafael Toledo; Universidade Federal de Santa Catarina, Brazil.
- 701 real road images, 12 surface/damage/sign classes including paved/unpaved roads, potholes, puddles and cracks; 352×288.
- Dataset page states CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Decision: PENDING. Useful terrain/environment candidate, but low resolution and road-vehicle viewpoint may limit relevance to a four-wheel suitcase-style assistant. Verify exact files and rights before acceptance.

## Additional candidate triage — StreetSurfaceVis
- Source record: https://zenodo.org/records/11449976 (indexed record: https://data.niaid.nih.gov/resources?id=zenodo_11449976)
- Creators: Alexandra Kapp, Edith Hoffmann, Esther Weigmann, Helena Mihaljevic.
- Described as 9,122 street-level images from Germany with road-surface type/quality labels; potentially relevant to environment-only sidewalk/road-surface perception, not evidence of an assistant robot traversing those surfaces.
- Indexed record reports CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/ . ShareAlike obligations and exact underlying image rights/privacy need review.
- Decision: PENDING / HOLD for intended PUI89 use until exact original files, capture metadata, third-party image rights and ShareAlike implications are verified. No download.

## Rejected candidate — Floor Type Detection Dataset
- Source: https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi:10.18419/DARUS-4353
- Although the metadata displays CC BY 4.0 for images, the dataset description explicitly says it is made available for academic use only. Reject for PUI89 commercial use; do not download.

Gate: 0 accepted / 0 downloaded / 0 hashed / 0 perception runs.

## New dataset lead — Ground Mobile Robot Perception Dataset (GMRPD) (2026-12-02)
- Original repository: https://github.com/HKUSTGZ-IADC/GMRPD
- Described as 3,896 real RGB-D images at 1280×720 with hand-labelled drivable-area/road-anomaly segmentation, 30 common ground-mobile-robot scenes and 18 anomaly types; RealSense D415 depth, invalid border pixels noted by publisher.
- Creator/publisher country, capture country, exact version, direct file URLs, dataset licence, commercial permission and third-party rights: NOT VERIFIED. Repository page does not expose an adequate licence statement in the reviewed metadata; download links include Google Drive/Lab NAS.
- Intended use: possible terrain/drivable-area evaluation, but environment imagery is not evidence that AI NOMAD itself traversed terrain.
- Decision: DISCOVERED / SOURCE VERIFIED / RIGHTS REVIEW REQUIRED / NOT DOWNLOADED / HOLD. No accepted data, SHA-256, annotation audit or inference.
