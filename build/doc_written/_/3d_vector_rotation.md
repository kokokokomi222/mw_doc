# Summary
Rotates a 3D vector by a rotation.

# Input Parameters
* [input:Rotate] (3D Vector) - Rotation given as Euler angles.
* [input:Rotated_3D_Vector] (3D Vector) - 3D vector to rotate.

# Output Values
* [output:Result] (3D Vector) - Rotated 3D vector.

# Usage
The Euler angles are three angles that represent a 3D rotation.
In Miliastra, the first component is the pitch
the second component is the yaw
and the third component is the roll
The angles follow the left-hand rule:
positive pitch rotates clockwise from the right,
positive yaw rotates clockwise from above,
positive roll rotates clockwise from the front.
The transformation is applied in the order of roll, pitch, then yaw.

Use this node to apply the rotation given by Euler angles to a 3D vector.
Consider using [node:get_entity_forward_vector], [node:get_entity_upward_vector],
or [node:get_entity_right_vector] instead
if you need to rotate a standard basis vector (such as `(1.0, 0.0, 0.0)`)
with an entity's rotation.

# Example
In this example, we want to create a prefab at a position
that is 2 meters forward and 2 meters right from the entity, relative to entity's rotation.
So we rotate `(2.0, 0.0, 2.0)` by the entity's rotation
and add it to the entity's location to compute the position of the prefab.
[image:3d_vector_rotation_example]

# Notes
* **TO BE ADDED**

# Performance
This node took ~2 units to run on average.

# See Also
* [node:direction_vector_to_rotation]

# Authors
* kokokokomi222