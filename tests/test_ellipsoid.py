import pytest
from shapely.geometry import LinearRing

from src.ellipsoid import ellipsoid_geometry


class Test_ellipsoid_geometry:
    def test_0(self, caplog):
        ring = ellipsoid_geometry(2.0, 1.0, origin=(1.0, -1.0), resolution=32)

        assert isinstance(ring, LinearRing)

        minx, miny, maxx, maxy = ring.bounds
        assert minx == pytest.approx(-1.0)
        assert maxx == pytest.approx(3.0)
        assert miny == pytest.approx(-2.0)
        assert maxy == pytest.approx(0.0)

    def test_1(self, caplog):
        with pytest.raises(ValueError, match="Semi-axis lengths must be positive"):
            ellipsoid_geometry(0.0, 1.0)

        with pytest.raises(ValueError, match="Semi-axis lengths must be positive"):
            ellipsoid_geometry(1.0, -1.0)

        with pytest.raises(ValueError, match="Resolution must be at least 4"):
            ellipsoid_geometry(1.0, 1.0, resolution=3)
