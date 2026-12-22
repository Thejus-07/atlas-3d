import numpy as np
import pytest

from atlas3d.geometry.camera import CameraIntrinsics


def test_intrinsic_matrix():

    camera = CameraIntrinsics(
        400, 450, 320, 240, 640, 480
    )

    expected = np.array([
        [400, 0, 320],
        [0, 450, 240],
        [0, 0, 1]
    ])

    assert np.allclose(camera.matrix, expected)


def test_inverse_intrinsic_matrix():

    camera = CameraIntrinsics.from_focal_length(
        640, 480, 400
    )

    assert np.allclose(
        camera.matrix @ camera.inverse_matrix,
        np.eye(3)
    )


def test_synthetic_camera_constructor():

    camera = CameraIntrinsics.from_focal_length(
        640, 480, 400
    )

    assert camera.fx == 400
    assert camera.fy == 400
    assert camera.cx == 320
    assert camera.cy == 240


@pytest.mark.parametrize(
    "fx, fy",
    [
        (0, 400),
        (-400, 400),
        (400, 0),
        (400, -400),
        (np.nan, 400),
        (400, np.inf)
    ]
)
def test_invalid_focal_lengths(fx, fy):

    with pytest.raises(ValueError):
        CameraIntrinsics(
            fx, fy, 320, 240, 640, 480
        )


@pytest.mark.parametrize(
    "width, height",
    [
        (0, 480),
        (640, -1),
        (640.5, 480),
        (True, 480)
    ]
)
def test_invalid_dimensions(width, height):

    with pytest.raises(ValueError):
        CameraIntrinsics(
            400, 400, 320, 240, width, height
        )
