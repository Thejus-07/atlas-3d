"""Image loading and metadata utilities for ATLAS 3D."""

from pathlib import Path

import cv2
import numpy as np


def load_image(path: str | Path) -> np.ndarray:
    """Load an image file as a uint8 RGB NumPy array."""

    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(
            f"Image not found: {path}"
        )

    if not path.is_file():
        raise ValueError(
            f"Expected an image file: {path}"
        )

    image = cv2.imread(
        str(path),
        cv2.IMREAD_COLOR
    )

    if image is None:
        raise ValueError(
            f"Unable to decode image: {path}"
        )

    rgb_image = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2RGB
    )

    return rgb_image


def get_image_metadata(image: np.ndarray) -> dict:
    """Return metadata for a valid uint8 RGB image."""

    if not isinstance(image, np.ndarray):
        raise TypeError(
            "Image must be a NumPy array."
        )

    if image.size == 0:
        raise ValueError(
            "Image cannot be empty."
        )

    if image.ndim != 3 or image.shape[2] != 3:
        raise ValueError(
            "Expected an RGB image with three channels."
        )

    if image.dtype != np.uint8:
        raise ValueError(
            "Expected uint8 image data."
        )

    height, width, channels = image.shape

    return {
        "width": width,
        "height": height,
        "channels": channels,
        "dtype": str(image.dtype),
        "color_space": "RGB",
        "total_pixels": width * height,
        "aspect_ratio": width / height,
        "memory_bytes": image.nbytes
    }
