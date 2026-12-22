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
