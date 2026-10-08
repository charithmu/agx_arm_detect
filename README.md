# agx_arm_detect

`agx_arm_detect` is the perception package for camera-agnostic detection tasks in Piper Studio. The first milestone is AprilTag detection, but the package boundary is intentionally broader so it can grow into object detection and pose-estimation pipelines later.

## Design Goals

- Consume the standardized camera interface from `agx_arm_wristcam`, not camera-vendor-specific topics.
- Start with AprilTag detection and tag-pose publication.
- Publish outputs in standard ROS topics and TF so downstream logic can stay decoupled from the detector implementation.
- Support wrist-mounted cameras first, then fixed cameras without breaking the interface.

## Planned Responsibilities

- Subscribe to configurable image and camera-info topics, defaulting to the standard wrist camera namespace.
- Publish detections, tag poses, and TF frames for detected tags.
- Carry package-owned configuration for tag families, tag sizes, and workspace tag maps.

## Implementation Instructions

1. Freeze the input and output interface before optimizing detector internals.
2. Start with AprilTag and keep other detection modes out until the tag path is stable.
3. Treat wrist-camera and fixed-camera setups as configuration differences, not separate APIs.
4. Publish enough metadata for downstream packages to choose tags, reject stale detections, and transform into planning frames.
5. Keep the detector package independent from motion execution.

## Validation Targets

- AprilTag detections from the standardized wrist-camera interface
- TF publication that downstream motion code can consume directly
- Replay-based validation before hardware-only validation