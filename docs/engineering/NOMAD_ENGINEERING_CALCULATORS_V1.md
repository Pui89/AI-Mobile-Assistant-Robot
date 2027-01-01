# NOMAD — Preliminary Engineering Calculators v1.1

## Included screening calculators

- Grade and rolling-resistance traction force:
  F = m g (sin(theta) + Crr cos(theta))
- Equal-share driven-wheel torque:
  T = F r / (N eta)
- No-slip wheel speed:
  rpm = v / (2 pi r) × 60
- Steady wheel-ground traction power:
  P = F v (negative indicates downhill assistance under the signed force convention)
- Rigid-body static lateral tipping factor:
  SF = g b / (a h)
- Ideal constant-deceleration braking distance:
  d = v² / (2 a)

## Input validation

Mass, radius, driven-wheel count, efficiency, speed, deceleration, rolling resistance, slope and stability inputs are validated for type, finiteness and physically meaningful sign/range. Driven-wheel count must be a positive integer; booleans are not accepted as numeric inputs.

## Required measured inputs before design decisions

Replace example inputs with controlled, traceable values for loaded mass, wheel radius, driven-wheel count, rolling resistance on each intended surface, slope envelope, centre-of-gravity height, support polygon, lateral acceleration, target speed and measured deceleration. Each result must record units, configuration, assumptions, safety factor and source evidence.

## Limitations

These are quasi-static/ideal screening equations. They omit acceleration transients, motor/gearbox maps, wheel slip, caster swivel and shimmy, uneven terrain, payload movement, handle pull, obstacle impacts, braking latency, controller limits, thermal derating, battery voltage sag and dynamic tip-over. Static tipping factor is not a stability certification. Braking distance excludes sensing and reaction time. Calculated torque is not an approved motor specification.

The module does not establish payload rating, following behavior, airline/cabin-baggage compliance, range or safe autonomous operation. Validate the actual product envelope and use guarded physical testing before operation.