import numpy as np
import pytest
from shapely.geometry import Polygon

from src.plot_ellipsoid_distance import compute_distance_grid, plot_ellipsoid_distance


class Test_plot_ellipsoid_distance:
    def test_0(self, caplog):
        fig, ax, distances, extent = plot_ellipsoid_distance(
            semi_axis_x=2.0,
            semi_axis_y=1.0,
            grid_size=5,
            padding=0.25,
        )

        assert distances.shape == (5, 5)

        center_value = distances[2, 2]
        assert np.isnan(center_value)

        corner_value = distances[0, 0]
        assert corner_value > 0.0

        assert isinstance(extent, tuple)
        assert len(extent) == 4

        fig.clf()


class Test_compute_distance_grid:
    def test_0(self, caplog):
        polygon = Polygon([(-1.0, -1.0), (1.0, -1.0), (1.0, 1.0), (-1.0, 1.0)])
        distances, extent = compute_distance_grid(
            polygon=polygon,
            grid_size=3,
            padding=0.5,
        )

        assert distances.shape == (3, 3)
        assert np.isnan(distances[1, 1])
        assert distances[0, 0] > 0.0
        assert len(extent) == 4

    def test_1(self, caplog):
        with pytest.raises(ValueError, match="grid_size must be at least 2"):
            compute_distance_grid(polygon=None, grid_size=1, padding=0.0)  # type: ignore[arg-type]

        with pytest.raises(ValueError, match="padding must be non-negative"):
            compute_distance_grid(polygon=None, grid_size=2, padding=-0.1)  # type: ignore[arg-type]
