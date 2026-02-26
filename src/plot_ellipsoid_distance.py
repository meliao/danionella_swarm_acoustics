"""Plot ellipsoid geometry with a distance-colored background."""

from __future__ import annotations

from typing import Tuple

import numpy as np
from matplotlib import pyplot as plt
from shapely.geometry import Point, Polygon

from src.ellipsoid import ellipsoid_geometry


def compute_distance_grid(
    polygon: Polygon,
    grid_size: int = 200,
    padding: float = 0.25,
) -> Tuple[np.ndarray, Tuple[float, float, float, float]]:
    """Compute distance-to-boundary grid for points outside the polygon."""

    if grid_size < 2:
        raise ValueError("grid_size must be at least 2.")
    if padding < 0:
        raise ValueError("padding must be non-negative.")

    minx, miny, maxx, maxy = polygon.bounds
    pad = padding * max(maxx - minx, maxy - miny)
    minx -= pad
    maxx += pad
    miny -= pad
    maxy += pad

    xs = np.linspace(minx, maxx, grid_size)
    ys = np.linspace(miny, maxy, grid_size)

    distances = np.empty((grid_size, grid_size), dtype=float)
    for iy, y in enumerate(ys):
        for ix, x in enumerate(xs):
            point = Point(x, y)
            # Treat boundary as inside so only exterior is distance-colored.
            if polygon.covers(point):
                distances[iy, ix] = np.nan
            else:
                distances[iy, ix] = polygon.exterior.distance(point)

    # imshow expects (left, right, bottom, top)
    return distances, (minx, maxx, miny, maxy)


def plot_ellipsoid_distance(
    semi_axis_x: float,
    semi_axis_y: float,
    origin: Tuple[float, float] = (0.0, 0.0),
    resolution: int = 64,
    grid_size: int = 200,
    padding: float = 0.25,
    cmap: str = "viridis",
):
    """Plot an ellipsoid and color the background by distance to its boundary."""

    ring = ellipsoid_geometry(
        semi_axis_x=semi_axis_x,
        semi_axis_y=semi_axis_y,
        origin=origin,
        resolution=resolution,
    )
    polygon = Polygon(ring)

    distances, extent = compute_distance_grid(
        polygon=polygon,
        grid_size=grid_size,
        padding=padding,
    )

    fig, ax = plt.subplots(figsize=(6, 6))
    masked = np.ma.masked_invalid(distances)
    cmap_instance = plt.get_cmap(cmap).copy()
    cmap_instance.set_bad(color="white")

    image = ax.imshow(
        masked,
        origin="lower",
        extent=extent,
        cmap=cmap_instance,
    )
    fig.colorbar(image, ax=ax, label="Distance to ellipsoid boundary")

    xs, ys = ring.xy
    ax.plot(xs, ys, color="black", linewidth=2.0)
    ax.set_aspect("equal", adjustable="box")
    ax.set_title("Ellipsoid Distance Field")
    ax.set_xlabel("x")
    ax.set_ylabel("y")

    return fig, ax, distances, extent


def main() -> None:
    plot_ellipsoid_distance(2.0, 1.0, origin=(1.0, 0.0))
    plt.show()


if __name__ == "__main__":
    main()
