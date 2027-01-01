# Summary
Calculates the dot product of two 3D vectors.

# Input Parameters
* [input:3D_Vector_1] (3D Vector) - 3D vector.
* [input:3D_Vector_2] (3D Vector) - 3D vector.

# Output Values
* [output:Result] (Floating Point Numbers) - The dot product of the two vectors.

# Usage
The dot product of two vectors is the product of the lengths of the two vectors
with the cosine of the angle between the two vectors.
Loosely speaking, the dot product tells us how close the directions of the two vectors are,
scaled by their magnitude.

If the first vector is `(a_1, a_2, a_3)` and the second vector is `(b_1, b_2, b_3)`,
the dot product of the two vectors is `a_1b_1 + a_2b_2 + a_3b_3`.

# Example
In this example, we want to check whether the entity that has this node graph mounted
is in front of the character that selects the tab.
We first take the relative position of the entity from the character.
Then, we take a dot product with the forward vector of the character.
If the angle between those two vectors are less than 90 degrees,
cosine of the angle will be positive and thus the dot product will be positive.
So we print `"I can see you"` if the dot product is positive.
[image:3d_vector_dot_product_example]

# Notes
* **TO BE ADDED**

# Performance
This node took ~2 units to run on average.

# See Also
* [node:3d_vector_angle]

# Authors
* kokokokomi222
