# Summary
Subtracts a 3D vector from a 3D vector.

# Input Parameters
* [input:3D_Vector_1] (3D Vector) - 3D vector to subtract from.
* [input:3D_Vector_2] (3D Vector) - 3D vector to subtract.

# Output Values
* [output:Result] (3D Vector) - Result of the subtraction.

# Usage
Use this node to subtract a 3D vector from a 3D vector.
Each component of the vectors are subtracted to produce the result.
If the first vector is `(a_1, a_2, a_3)` and the second vector is `(b_1, b_2, b_3)`,
the result of the subtraction is `(a_1-b_1, a_2-b_2, a_3-b_3)`.

Use [node:3d_vector_addition] to add instead.

# Example
In this example, we get the distance from the entity and the character that selected the tab.
We subtract the location of the entity from the location of the character
to get the relative position of the entity from the character.
Then we get the length of that vector to compute the distance.
One can use [node:distance_between_two_coordinate_points] instead as well.
[image:3d_vector_subtraction_example]

# Notes
* **TO BE ADDED**

# Performance
This node took ~2 units to run on average.

# See Also
* [node:3d_vector_addition]

# Authors
* kokokokomi222
