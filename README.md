# ATLAS 3D
## Real-Time 3D Spatial Intelligence Engine

ATLAS 3D is an independent computer vision and AI
portfolio project for reconstructing indoor environments
and reasoning about their three-dimensional structure.

### Planned capabilities
- Image processing and feature matching
- Camera calibration and visual odometry
- SLAM and monocular depth estimation
- Point cloud and 3D reconstruction
- Semantic mapping and Gaussian Splatting
- Spatial reasoning and multimodal AI
- Live camera integration
- Interactive browser-based 3D visualization

### Project editions
- ATLAS 3D Full
- ATLAS 3D Lite (CPU compatible)
- ATLAS 3D Interactive Demo

### Current status
Day 1: Initial preprocessing engine implemented.
All 18 automated tests passed.
Preprocessing benchmark completed on Colab CPU.
Full reconstruction remains unimplemented.

### Development
Source code: GitHub
Compute: Google Colab / Kaggle
Persistent assets: Google Drive (limited)
Models: Hugging Face, subject to licensing

No local development installation is required
for the initial cloud workflow.

### Documentation
- [Progress](PROGRESS.md)
- [Changelog](CHANGELOG.md)
- [Architecture](docs/ARCHITECTURE.md)

### License
MIT for original project source code.
Third-party models and datasets may have other licenses.

## Day 2 Development Milestone

ATLAS 3D now includes:

- RGB image loading and metadata extraction.
- Validated pinhole camera intrinsics.
- Intrinsic and inverse intrinsic matrices.
- Vectorized 3D-to-2D perspective projection.
- 2D-to-3D back-projection using known Z-depth.
- Image boundary validation.
- Synthetic 3D cube projection.
- Synthetic RGB-D point cloud with 19,200 points.

### Validation

- 60 automated tests passed.
- Six geometry benchmark workloads verified.
- Largest benchmark: 921,600 points.
- Maximum benchmark round-trip error: 6.217e-15.

### Current limitations

The system uses synthetic camera parameters and known
depth values. Real-world reconstruction, camera tracking,
AI depth estimation and semantic mapping are not yet
implemented.

Benchmark timings measure individual geometry operations,
not end-to-end engine performance.

Detailed results:
`docs/experiments/day02.json`
