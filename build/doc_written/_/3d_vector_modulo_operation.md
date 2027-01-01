# Summary
Calculates the length of a 3D vector.

# Input Parameters
* [input:3D_Vector] (3D Vector) - 3D vector.

# Output Values
* [output:Result] (Floating Point Numbers) - Length of the 3D vector.

# Usage
This node calculates the length of a 3D vector.
If the input vector is `(a_1, a_2, a_3)`,
the length of this vector is `sqrt(a_1^2 + a_2^2 + a_3^2)`,
where `sqrt` is the square root function.

Use [node:distance_between_two_coordinate_points] instead
to calculate the distance between two points.
Use [node:3d_vector_normalization] instead
to normalize a 3D vector.

# Example
In this example, we get the distance from the entity and the character that selected the tab.
We subtract the location of the entity from the location of the character
to get the relative position of the entity from the character.
Then we get the length of that vector to compute the distance.
One can use [node:distance_between_two_coordinate_points] instead as well.
[image:3d_vector_subtraction_example]

# Notes
* This node is very badly named. A better name would be "3D Vector Length".

# Performance
This node took ~1 unit to run on average.

# See Also
* [node:3d_vector_normalization]
* [node:distance_between_two_coordinate_points]

# Authors
* kokokokomi222
