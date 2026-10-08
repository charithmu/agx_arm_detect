"""Shared contract constants for the agx_arm_detect package.

Scope is intentionally AprilTag-only for the first milestone. Other detection
modes (object detection, pose estimation) are out of scope until the AprilTag
path is end-to-end stable. New modes should be added additively under the same
`/detections/<mode>` namespace rather than reworking these constants.
"""

# AprilTag detectors require a rectified image. `agx_arm_wristcam` is responsible
# for either publishing `image_rect` directly or inserting an image_proc chain
# under the standard wrist camera namespace.
DEFAULT_INPUT_TOPICS = {
    "image_rect": "/wrist_camera/color/image_rect",
    "camera_info": "/wrist_camera/color/camera_info",
}

# AprilTag-only outputs for the first milestone.
DEFAULT_OUTPUT_TOPICS = {
    "detections": "/detections/apriltag",
    "tag_pose": "/detections/tag_pose",
}

# Message types pinned for the cross-package contract. graspgen and
# manipulation must subscribe using these exact types.
DETECTION_MSG_TYPE = "apriltag_msgs/msg/AprilTagDetectionArray"
TAG_POSE_MSG_TYPE = "geometry_msgs/msg/PoseStamped"

DEFAULT_TAG_FRAME_PREFIX = "tag"