# Danionella swarm acoustic modeling

## Proof-of-concept steps

1. Use the `shapely` package to define an ellipsoidal geometry. This will look like a function taking in geometric parameters (2 semi-axes and an origin point), and returning a `shapely.Geometry` object. My guess is this will most easily be created via a `LinearRing` composed with a linear transformation. 
2. A plotting script which initializes an ellipsoid, and then plots the ellipsoid. The background of the figure outside of the ellipsoid is colored by the distance from the point to the ellipsoid. This requires the computation of distance to the nearest point on the ellipsoid, which may be built-in to `shapely`, or it may need to be implemented.


## General coding standards

1. `ruff` will be used to lint and format the Python code.
2. All source files inside `src/*.py` will have a matching test file inside `tests/test_*.py`. The tests will be written in the `pytest` framework. Each object (functions and classdefs) `foo` inside `src/bar.py` will have an accompanying `Test_foo` class in `tests/test_bar.py`. The member functions of `Test_foo` will be ordered `test_0(self, caplog)`, `test_1(self, caplog)`, and so on.