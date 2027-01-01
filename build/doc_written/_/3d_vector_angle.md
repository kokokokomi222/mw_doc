# Summary
Calculates the angle between two 3D vectors.

# Input Parameters
* [input:3D_Vector_1] (3D Vector) - 3D vector. Must not be a zero vector.
* [input:3D_Vector_2] (3D Vector) - 3D vector. Must not be a zero vector.

# Output Values
* [output:Angle_(Radians)] (Floating Point Numbers) - The angle between the two vectors. Unit is radians. This value is always between 0 and π, inclusive of both ends.

# Usage
Use this node to compute the angle between two vectors.

# Example
In this example, we have a node graph mounted on an entity
with a collision trigger configured to trigger with characters.
When a character enters the collision trigger,
we get the forward vector of the entity and the entered character
and compute the angle between the two vectors.
If the angle is greater than 90 degrees,
we print the message `"You are going the wrong way!"`.
As a result, when character is generally moving
in the opposite direction of the entity's forward vector,
the warning will be printed.
[image:3d_vector_angle_example]

# Notes
* If one of the vector is a zero vector (i.e. `(0.0, 0.0, 0.0)`),
  this node raises "Vector is 0" error and returns `NaN` (not a number).

# Performance
This node took ~1 unit to run on average.

# See Also
* [node:3d_vector_dot_product]

# Authors
* kokokokomi222
