import numpy as np
import pytest

from atlas3d.geometry.camera import CameraIntrinsics

from atlas3d.geometry.projection import (
    project_points,
    points_in_image,
    backproject_points
)


@pytest.fixture
def camera():

    return CameraIntrinsics.from_focal_length(
        640, 480, 400
    )


def test_known_projection(camera):

    points = np.array([
        [0, 0, 4],
        [1, 0.5, 4],
        [-1, -0.5, 4]
    ])

    expected = np.array([
        [320, 240],
        [420, 290],
        [220, 190]
    ])

    assert np.allclose(
        project_points(points, camera),
        expected
    )


def test_known_backprojection(camera):

    pixels = np.array([[420, 290]])
    depths = np.array([4])

    expected = np.array([[1, 0.5, 4]])

    assert np.allclose(
        backproject_points(pixels, depths, camera),
        expected
    )


def test_random_round_trip(camera):

    rng = np.random.default_rng(42)

    points = rng.uniform(
        low=[-5, -5, 0.5],
        high=[5, 5, 20],
        size=(1000, 3)
    )

    pixels = project_points(points, camera)

    recovered = backproject_points(
        pixels,
        points[:, 2],
        camera
    )

    assert np.allclose(
        points,
        recovered,
        atol=1e-10,
        rtol=0
    )


def test_image_boundaries(camera):

    pixels = np.array([
        [0, 0],
        [639, 479],
        [640, 480],
        [-1, 10],
        [10, -1],
        [np.nan, 20],
        [20, np.inf]
    ])

    expected = [
        True, True, False, False,
        False, False, False
    ]

    assert np.array_equal(
        points_in_image(pixels, camera),
        expected
    )


@pytest.mark.parametrize("depth", [0, -1, np.nan, np.inf])
def test_invalid_projection_depth(camera, depth):

    with pytest.raises(ValueError):
        project_points([[1, 1, depth]], camera)


@pytest.mark.parametrize("depth", [0, -1, np.nan, np.inf])
def test_invalid_backprojection_depth(camera, depth):

    with pytest.raises(ValueError):
        backproject_points(
            [[320, 240]],
            [depth],
            camera
        )


def test_invalid_projection_shape(camera):

    with pytest.raises(ValueError):
        project_points([[1, 2]], camera)


def test_invalid_pixel_shape(camera):

    with pytest.raises(ValueError):
        backproject_points(
            [[1, 2, 3]],
            [4],
            camera
        )


def test_mismatched_depth_count(camera):

    with pytest.raises(ValueError):
        backproject_points(
            [[320, 240], [420, 290]],
            [4],
            camera
        )


def test_invalid_depth_shape(camera):

    with pytest.raises(ValueError):
        backproject_points(
            [[320, 240]],
            [[4]],
            camera
        )


def test_empty_point_batch(camera):

    points = np.empty((0, 3))

    pixels = project_points(points, camera)

    assert pixels.shape == (0, 2)

    recovered = backproject_points(
        pixels,
        np.empty(0),
        camera
    )

    assert recovered.shape == (0, 3)


def test_projection_input_not_modified(camera):

    points = np.array([[1.0, 0.5, 4.0]])
    original = points.copy()

    project_points(points, camera)

    assert np.array_equal(points, original)


def test_depth_ambiguity(camera):

    points = np.array([
        [0.5, 0.25, 2],
        [1.0, 0.5, 4],
        [1.5, 0.75, 6]
    ])

    pixels = project_points(points, camera)

    assert np.allclose(
        pixels,
        [[420, 290]] * 3
    )
