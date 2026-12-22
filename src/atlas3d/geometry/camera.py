"""Pinhole camera geometry for ATLAS 3D."""

from dataclasses import dataclass
from numbers import Integral

import numpy as np


@dataclass(frozen=True)
class CameraIntrinsics:
    """Intrinsic parameters of an ideal pinhole camera."""

    fx: float
    fy: float
    cx: float
    cy: float
    width: int
    height: int

    def __post_init__(self):

        values = [
            self.fx,
            self.fy,
            self.cx,
            self.cy
        ]

        if not np.all(np.isfinite(values)):
            raise ValueError(
                "Camera parameters must be finite."
            )

        if self.fx <= 0 or self.fy <= 0:
            raise ValueError(
                "Focal lengths must be positive."
            )

        for dimension in (self.width, self.height):
            if (
                isinstance(dimension, bool)
                or not isinstance(dimension, Integral)
                or dimension <= 0
            ):
                raise ValueError(
                    "Image dimensions must be positive integers."
                )

    @property
    def matrix(self) -> np.ndarray:
        """Return the 3x3 camera intrinsic matrix."""

        return np.array(
            [
                [self.fx, 0.0, self.cx],
                [0.0, self.fy, self.cy],
                [0.0, 0.0, 1.0]
            ],
            dtype=np.float64
        )

    @property
    def inverse_matrix(self) -> np.ndarray:
        """Return the inverse intrinsic matrix."""

        return np.linalg.inv(self.matrix)

    @classmethod
    def from_focal_length(
        cls,
        width: int,
        height: int,
        focal_length: float
    ):
        """Create a synthetic centred pinhole camera."""

        return cls(
            fx=focal_length,
            fy=focal_length,
            cx=width / 2.0,
            cy=height / 2.0,
            width=width,
            height=height
        )
