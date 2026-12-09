# NOMAD Side-by-Side Simulator (software-only)

This folder contains a deterministic, standard-library-only policy demonstrator for the NOMAD Side-by-Side design proposal.

## Run locally

From the repository root:

```bash
python -m unittest discover -s tests -v
python simulation/nomad_side_by_side_sim.py
```

No third-party package, cloud service, camera, sensor, robot, or motor is accessed.

## Scope and limitations

- Inputs are synthetic, pre-estimated values; this does not implement computer vision, owner identification, localization, mapping, route planning, dynamics, collision physics, or motor control.
- The simulator checks deterministic safety-policy decisions and state/reason outputs only.
- The default numeric values are illustrative software-test fixtures, not approved product limits or safe operating thresholds.
- A passing test suite does not establish physical safety, public-space readiness, regulatory compliance, or real-world performance.
- The simulator must never be connected directly to a drive interface.

Scenario mapping: SB-01 through SB-16 in `scenario_catalog()`. Unit tests also cover speed clamping, negative speed handling, and human-acknowledged fault reset.

**Maturity:** simulator code and unit tests are proposed in this PR. They are not run/verified until execution evidence is recorded.
