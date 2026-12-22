"""Automated tests for image preprocessing."""

import numpy as np
import pytest

from atlas3d.vision.preprocessing import (
    validate_rgb_image,
    to_grayscale,
    gaussian_blur,
    detect_edges,
    preprocess_image
)


@pytest.fixture
def sample_image():
    """Generate a controlled synthetic RGB image."""

    image = np.zeros((100, 100, 3), dtype=np.uint8)
    image[25:75, 25:75] = 255

    return image


def test_valid_rgb_image(sample_image):
    validate_rgb_image(sample_image)


def test_invalid_input_type():
    with pytest.raises(TypeError):
        validate_rgb_image("invalid image")


def test_empty_image():
    image = np.empty((0, 0, 3), dtype=np.uint8)

    with pytest.raises(ValueError):
        validate_rgb_image(image)


def test_invalid_channels():
    image = np.zeros((100, 100), dtype=np.uint8)

    with pytest.raises(ValueError):
        validate_rgb_image(image)


def test_invalid_dtype():
    image = np.zeros((100, 100, 3), dtype=np.float32)

    with pytest.raises(ValueError):
        validate_rgb_image(image)


def test_grayscale_shape(sample_image):
    gray = to_grayscale(sample_image)

    assert gray.shape == (100, 100)
    assert gray.dtype == np.uint8


def test_grayscale_conversion():
    image = np.array(
        [[[255, 0, 0], [0, 255, 0], [0, 0, 255]]],
        dtype=np.uint8
    )

    gray = to_grayscale(image)

    expected = np.array([[76, 150, 29]])

    np.testing.assert_allclose(gray, expected, atol=1)


def test_gaussian_blur(sample_image):
    gray = to_grayscale(sample_image)
    blurred = gaussian_blur(gray, 5)

    assert blurred.shape == gray.shape
    assert blurred.dtype == gray.dtype
    assert not np.array_equal(gray, blurred)


@pytest.mark.parametrize("kernel_size", [0, -1, 2, 4])
def test_invalid_kernel(sample_image, kernel_size):
    gray = to_grayscale(sample_image)

    with pytest.raises(ValueError):
        gaussian_blur(gray, kernel_size)


def test_edge_detection(sample_image):
    gray = to_grayscale(sample_image)
    edges = detect_edges(gray)

    assert edges.shape == gray.shape
    assert edges.dtype == np.uint8
    assert np.count_nonzero(edges) > 0
    assert set(np.unique(edges)).issubset({0, 255})


def test_uniform_image_has_no_edges():
    image = np.full((100, 100), 128, dtype=np.uint8)
    edges = detect_edges(image)

    assert np.count_nonzero(edges) == 0


def test_invalid_thresholds(sample_image):
    gray = to_grayscale(sample_image)

    with pytest.raises(ValueError):
        detect_edges(gray, 150, 50)


def test_invalid_edge_input(sample_image):
    with pytest.raises(ValueError):
        detect_edges(sample_image)


def test_complete_pipeline(sample_image):
    results = preprocess_image(sample_image)

    assert set(results.keys()) == {
        "grayscale",
        "blurred",
        "edges"
    }

    for output in results.values():
        assert output.shape == (100, 100)
        assert output.dtype == np.uint8


def test_input_not_modified(sample_image):
    original = sample_image.copy()

    preprocess_image(sample_image)

    assert np.array_equal(sample_image, original)
