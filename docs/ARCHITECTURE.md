# ATLAS 3D — Architecture

## Purpose
Modular indoor 3D reconstruction and spatial intelligence.

## Planned processing pipeline
Camera/Image Input
    -> Image Preprocessing
    -> Feature Extraction and Matching
    -> Camera Geometry / Visual Odometry
    -> Depth Estimation
    -> 3D Reconstruction
    -> Semantic Mapping
    -> Spatial Reasoning
    -> Browser Visualization

This is a proposed architecture, not yet implemented.

## Module responsibilities
- core: shared configuration and utilities
- vision: image processing and feature matching
- geometry: calibration and geometric operations
- odometry: motion estimation and SLAM
- depth: monocular depth estimation
- reconstruction: point clouds and scene geometry
- semantics: semantic mapping
- splatting: Gaussian Splatting
- reasoning: spatial intelligence
- visualization: interactive rendering
- pipeline: module orchestration

## Portability
Core Python modules must not depend on Colab APIs.
Environment-specific adapters will be isolated.

The Lite edition will target CPU execution.
Heavy workflows may require separately configured
cloud GPU environments.

## Reproducibility
Record dependency versions, dataset sources,
model licenses, manifests and SHA-256 checksums.
Verify Docker and dependency compatibility later.

## Day 2 Development Milestone

### Image input layer

Module: `src/atlas3d/vision/image_io.py`

Responsibilities:

- Load image files.
- Convert OpenCV BGR images into RGB.
- Validate image inputs.
- Extract image metadata.

### Camera geometry layer

Module: `src/atlas3d/geometry/camera.py`

Responsibilities:

- Store camera intrinsic parameters.
- Validate focal lengths and image dimensions.
- Construct intrinsic and inverse intrinsic matrices.

Module: `src/atlas3d/geometry/projection.py`

Responsibilities:

- Project camera-space 3D points into image pixels.
- Validate image boundaries.
- Back-project pixels using known Z-depth.

### Coordinate conventions

- Camera X: right.
- Camera Y: down.
- Camera Z: forward.
- Image u: right.
- Image v: down.
- NumPy indexing: image[v, u].

### Synthetic reconstruction experiment

RGB image + known depth map + camera intrinsics
produce a coloured camera-space point cloud.

This experiment currently resides in the development
notebook rather than a reusable reconstruction module.

### Provisional performance configuration

- Lite camera input: 640 x 480.
- Full camera input: 1280 x 720.
- Initial CPU dense reconstruction: 320 x 240.
- Sparse geometry: initially up to 10,000 points.
- Geometry calculations: float64.

Input resolution and reconstruction resolution may
differ. Camera intrinsics must be scaled consistently
when resizing images.

These are provisional engineering choices, not final
performance guarantees.

### Next architecture component

Feature detection and matching will provide visual
correspondences for future camera pose estimation,
visual odometry and SLAM.
