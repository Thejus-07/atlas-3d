import cv2
import numpy as np
import pytest

from atlas3d.vision.image_io import (
    load_image,
    get_image_metadata
)


def test_rgb_image_loading(tmp_path):

    original = np.zeros((20, 30, 3), dtype=np.uint8)
    original[:] = (255, 100, 20)

    path = tmp_path / "test.png"

    assert cv2.imwrite(
        str(path),
        cv2.cvtColor(original, cv2.COLOR_RGB2BGR)
    )

    loaded = load_image(path)

    assert np.array_equal(original, loaded)


def test_missing_image(tmp_path):

    with pytest.raises(FileNotFoundError):
        load_image(tmp_path / "missing.png")


def test_directory_input(tmp_path):

    with pytest.raises(ValueError):
        load_image(tmp_path)


def test_corrupt_image(tmp_path):

    path = tmp_path / "corrupt.png"
    path.write_bytes(b"not a valid image")

    with pytest.raises(ValueError):
        load_image(path)


def test_image_metadata():

    image = np.zeros((480, 640, 3), dtype=np.uint8)

    metadata = get_image_metadata(image)

    assert metadata["width"] == 640
    assert metadata["height"] == 480
    assert metadata["channels"] == 3
    assert metadata["dtype"] == "uint8"
    assert metadata["color_space"] == "RGB"
    assert metadata["total_pixels"] == 307200
    assert metadata["memory_bytes"] == 921600
    assert metadata["aspect_ratio"] == pytest.approx(4 / 3)


def test_metadata_invalid_type():

    with pytest.raises(TypeError):
        get_image_metadata("invalid")


@pytest.mark.parametrize(
    "image",
    [
        np.zeros((0, 0, 3), dtype=np.uint8),
        np.zeros((10, 10), dtype=np.uint8),
        np.zeros((10, 10, 4), dtype=np.uint8),
        np.zeros((10, 10, 3), dtype=np.float32)
    ]
)
def test_invalid_image_metadata(image):

    with pytest.raises(ValueError):
        get_image_metadata(image)
