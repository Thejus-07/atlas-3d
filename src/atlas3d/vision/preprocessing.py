"""Image preprocessing utilities for ATLAS 3D."""

import cv2
import numpy as np


def validate_rgb_image(image: np.ndarray) -> None:
    """Validate an 8-bit RGB image."""

    if not isinstance(image, np.ndarray):
        raise TypeError("Image must be a NumPy array.")

    if image.size == 0:
        raise ValueError("Image cannot be empty.")

    if image.ndim != 3 or image.shape[2] != 3:
        raise ValueError("Expected an RGB image with 3 channels.")

    if image.dtype != np.uint8:
        raise ValueError("Image must use uint8 pixel values.")


def to_grayscale(image: np.ndarray) -> np.ndarray:
    """Convert an RGB image to grayscale."""

    validate_rgb_image(image)

    return cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)


def gaussian_blur(
    image: np.ndarray,
    kernel_size: int = 5
) -> np.ndarray:
    """Smooth an image using a Gaussian filter."""

    if kernel_size < 1 or kernel_size % 2 == 0:
        raise ValueError(
            "Kernel size must be a positive odd integer."
        )

    return cv2.GaussianBlur(
        image,
        (kernel_size, kernel_size),
        0
    )


def detect_edges(
    image: np.ndarray,
    low_threshold: int = 50,
    high_threshold: int = 150
) -> np.ndarray:
    """Detect edges in an 8-bit grayscale image."""

    if image.ndim != 2 or image.dtype != np.uint8:
        raise ValueError("Expected a uint8 grayscale image.")

    if not 0 <= low_threshold < high_threshold <= 255:
        raise ValueError("Invalid Canny thresholds.")

    return cv2.Canny(
        image,
        low_threshold,
        high_threshold
    )


def preprocess_image(
    image: np.ndarray,
    kernel_size: int = 5,
    low_threshold: int = 50,
    high_threshold: int = 150
) -> dict[str, np.ndarray]:
    """Generate preprocessing outputs from an RGB image."""

    gray = to_grayscale(image)
    blurred = gaussian_blur(gray, kernel_size)

    edges = detect_edges(
        blurred,
        low_threshold,
        high_threshold
    )

    return {
        "grayscale": gray,
        "blurred": blurred,
        "edges": edges
    }
