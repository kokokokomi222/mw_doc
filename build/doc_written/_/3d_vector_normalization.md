# Summary
Normalizes a 3D vector.

# Input Parameters
* [input:3D_Vector] (3D Vector) - 3D vector.

# Output Values
* [output:Result] (3D Vector) - Normalized vector.

# Usage
This node normalizes a 3D vector,
scaling the vector so that the length of the vector is 1.
If the input vector is `(a_1, a_2, a_3)`,
the normalized vector is `(a_1/d, a_2/d, a_3/d)`
where `d` is the length of the vector, `sqrt(a_1^2 + a_2^2 + a_3^2)`.

# Example
In this example, we compute a normalized vector
toward the direction of the entity
from the character that selects the tab.
We compute this by getting the relative location of the entity from the character
and then normalizing that vector using this node.
[image:3d_vector_normalization_example]

# Notes
* If [input:3D_Vector] is the zero vector, `(0.0, 0.0, 0.0)`,
  this node raises "Vector is 0" error and returns the zero vector.

# Performance
This node took ~1 unit to run on average.

# See Also
* [node:3d_vector_modulo_operation]
* [node:3d_vector_zoom]

# Authors
* kokokokomi222
