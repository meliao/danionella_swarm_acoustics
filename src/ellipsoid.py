"""Geometry helpers for ellipsoidal (elliptical) shapes."""

from __future__ import annotations

from typing import Tuple

from shapely import affinity
from shapely.geometry import LinearRing, Point


def ellipsoid_geometry(
    semi_axis_x: float,
    semi_axis_y: float,
    origin: Tuple[float, float] = (0.0, 0.0),
    resolution: int = 64,
) -> LinearRing:
    """Return a shapely geometry representing a 2D ellipsoid (ellipse).

    Parameters
    ----------
    semi_axis_x
        Semi-axis length in the x-direction.
    semi_axis_y
        Semi-axis length in the y-direction.
    origin
        (x, y) center of the ellipsoid.
    resolution
        Number of segments used to approximate the curve.
    """

    if semi_axis_x <= 0 or semi_axis_y <= 0:
        raise ValueError("Semi-axis lengths must be positive.")
    if resolution < 4:
        raise ValueError("Resolution must be at least 4.")

    unit_circle = Point(0.0, 0.0).buffer(1.0, quad_segs=resolution)
    ring = LinearRing(unit_circle.exterior.coords)
    ring = affinity.scale(ring, xfact=semi_axis_x, yfact=semi_axis_y, origin=(0.0, 0.0))
    ring = affinity.translate(ring, xoff=origin[0], yoff=origin[1])
    return ring
