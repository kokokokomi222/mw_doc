# Summary
Scales a 3D vector.

# Input Parameters
* [input:3D_Vector] (3D Vector) - 3D vector to scale.
* [input:Zoom_Multiplier] (Floating Point Numbers) - Scale factor.

# Output Values
* [output:Result] (3D Vector) - Scaled vector.

# Usage
Use this node to scale a 3D vector.
If the input vector is `(a_1, a_2, a_3)`
and the zoom multiplier is `z`
then the resulting vector is `(a_1*z, a_2*z, a_3*z)`.

# Example
We have a skill that signals the server node graph.
We add the location of the entity with the forward vector of the entity scaled by 5,
and create a prefab at that location.
As the result, an entity is created 5 meters in front of the character that used the skill.
[image:3d_vector_zoom_example]

# Notes
* **TO BE ADDED**

# Performance
This node took ~2 units to run on average.

# See Also
* [node:3d_vector_normalization]

# Authors
* kokokokomi222
