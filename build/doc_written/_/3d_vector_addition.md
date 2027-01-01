# Summary
Adds two 3D vectors.

# Input Parameters
* [input:3D_Vector_1] (3D Vector) - First 3D vector to add.
* [input:3D_Vector_2] (3D Vector) - Second 3D vector to add.

# Output Values
* [output:Result] (3D Vector) - Sum of the two vectors.

# Usage
Use this node to add two 3D vectors.
Each component of the vectors are added to produce the result.
If the first vector is `(a_1, a_2, a_3)` and the second vector is `(b_1, b_2, b_3)`,
the result of the addition of the two vectors is `(a_1+b_1, a_2+b_2, a_3+b_3)`.

Use [node:3d_vector_subtraction] to subtract instead.

# Example
We have a skill that signals the server node graph.
We add the location of the entity with the forward vector of the entity,
and create a prefab at that location.
As the result, an entity is created 1 meter in front of the character that used the skill.
[image:3d_vector_addition_example]

# Notes
* **TO BE ADDED**

# Performance
This node took ~2 units to run on average.

# See Also
* [node:3d_vector_subtraction]

# Authors
* kokokokomi222