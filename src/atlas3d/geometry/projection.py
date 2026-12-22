"""Perspective projection utilities for ATLAS 3D."""

import numpy as np

from .camera import CameraIntrinsics


def project_points(
    points: np.ndarray,
    camera: CameraIntrinsics
) -> np.ndarray:
    """Project Nx3 camera-space points into Nx2 pixel coordinates."""

    points = np.asarray(points, dtype=np.float64)

    if points.ndim != 2 or points.shape[1] != 3:
        raise ValueError(
            "Expected points with shape (N, 3)."
        )

    if not np.all(np.isfinite(points)):
        raise ValueError(
            "Points must contain finite coordinates."
        )

    if np.any(points[:, 2] <= 0):
        raise ValueError(
            "All points must have positive depth."
        )

    # Convert camera-space points to homogeneous image coordinates
    homogeneous = points @ camera.matrix.T

    # Perspective division
    pixels = (
        homogeneous[:, :2]
        / homogeneous[:, 2:3]
    )

    return pixels


def points_in_image(
    pixels: np.ndarray,
    camera: CameraIntrinsics
) -> np.ndarray:
    """Return a boolean mask for points inside image bounds."""

    pixels = np.asarray(pixels, dtype=np.float64)

    if pixels.ndim != 2 or pixels.shape[1] != 2:
        raise ValueError(
            "Expected pixels with shape (N, 2)."
        )

    u = pixels[:, 0]
    v = pixels[:, 1]

    return (
        np.isfinite(u)
        & np.isfinite(v)
        & (u >= 0)
        & (u < camera.width)
        & (v >= 0)
        & (v < camera.height)
    )


def backproject_points(
    pixels: np.ndarray,
    depths: np.ndarray,
    camera: CameraIntrinsics
) -> np.ndarray:
    """Recover Nx3 camera-space points from pixels and known Z-depths."""

    pixels = np.asarray(pixels, dtype=np.float64)
    depths = np.asarray(depths, dtype=np.float64)

    if pixels.ndim != 2 or pixels.shape[1] != 2:
        raise ValueError(
            "Expected pixels with shape (N, 2)."
        )

    if depths.ndim != 1:
        raise ValueError(
            "Expected depths with shape (N,)."
        )

    if len(pixels) != len(depths):
        raise ValueError(
            "Each pixel must have a corresponding depth."
        )

    if not np.all(np.isfinite(pixels)):
        raise ValueError(
            "Pixel coordinates must be finite."
        )

    if not np.all(np.isfinite(depths)):
        raise ValueError(
            "Depth values must be finite."
        )

    if np.any(depths <= 0):
        raise ValueError(
            "Depth values must be positive."
        )

    # Convert pixels to homogeneous coordinates
    homogeneous = np.column_stack(
        (pixels, np.ones(len(pixels)))
    )

    # Recover normalized camera rays
    rays = homogeneous @ camera.inverse_matrix.T

    # Scale each ray by its known Z-depth
    points = rays * depths[:, None]

    return points
