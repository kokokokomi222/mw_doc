# Summary
Calculates the cross product of two 3D vectors.

# Input Parameters
* [input:3D_Vector_1] (3D Vector) - 3D vector.
* [input:3D_Vector_2] (3D Vector) - 3D vector.

# Output Values
* [output:Result] (3D Vector) - the cross product of the two vectors.

# Usage
The cross product of two vectors is a vector that is normal (or perpendicular) to both input vectors.
The magnitude of the cross product is determined by
the area of the parallelogram that is spanned by the input vectors.
The direction of the cross product can be visualized by the right-hand rule:
if you point the index finger of your right hand in the direction of the first vector
and point the middle finger of your right hand in the direction of the second vector,
then the thumb points towards the cross product of the two vectors.

If the first vector is `(a_1, a_2, a_3)` and the second vector is `(b_1, b_2, b_3)`,
the cross product of the two vectors is `(a_2b_3-a_3b_2, a_1b_3-a_3b_1, a_1b_2-a_2b_1)`.

# Example
In this example, we want to know whether a segment of a path
is going clockwise or counterclockwise around an entity.
We first get the relative location of the two waypoints of the path from the entity.
We compute the cross product of those two vectors.
If the segment of the path was going clockwise, the cross product would point upward.
Otherwise, it would point downward.
Thus, we get the y component of the cross product and test whether it is positive.
If it is positive, we print `"Clockwise"`. Otherwise, we print `"Counterclockwise"`.
[image:3d_vector_cross_product_example]

# Notes
* **TO BE ADDED**

# Performance
This node took ~2 units to run on average.

# See Also
* **TO BE ADDED**

# Authors
* kokokokomi222
