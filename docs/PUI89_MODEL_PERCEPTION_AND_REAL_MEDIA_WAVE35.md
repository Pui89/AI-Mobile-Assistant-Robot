# AI NOMAD — Multi-Model Perception & Real-Media Integration (Wave 35)

## P07 — Human-aware navigation scene and free-space perception
Candidate stack: DINOv2 / Grounding DINO / RT-DETR / D-FINE; SAM 2.1 / SegFormer; MMTracking / ByteTrack / CoTracker; LightGlue / SuperPoint for visual correspondence; depth and geometry cues.

## P08 — Wheel-terrain interaction and traction-risk estimation
Candidate stack: MobileNetV3 / DINOv2 surface features; RAFT / MMFlow motion; XGBoost / TCN / GRU using wheel odometry and IMU; Anomalib and calibrated uncertainty.

## Real media required
Capture real four-wheel robot videos and stills across indoor/outdoor routes, ramps, rough ground, wet floors, gravel, grass and crowds. Synchronize RGB/depth, odometry, IMU, wheel speed and measured slip/traction labels. Split by route/site/visit/trial.

## Use boundary
Compact four-wheel mobile assistant; not a quadruped or bodyguard. No identity labels. Navigation cues are advisory; no autonomous movement is authorized by this registry. All model candidates remain HOLD/DISCOVERY_ONLY.