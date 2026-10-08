# agx_arm_detect Agent Guide

- This package consumes standardized camera data and produces perception outputs such as AprilTag detections.
- Do not couple this package to a specific camera vendor. Depend on the `agx_arm_wristcam` contract instead.
- Start with AprilTag detection only. Keep future detection modes additive rather than redesigning the package around them now.
- Publish standard ROS messages and TF whenever practical so downstream packages can remain detector-agnostic.
- Keep detector internals separate from task logic and motion execution.