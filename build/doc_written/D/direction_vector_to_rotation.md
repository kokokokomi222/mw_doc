# Summary
Gets rotation from a direction.

# Input Parameters
* [input:Forward_Vector] (3D Vector) - Forward direction to rotate toward.
* [input:Upward_Vector] (3D Vector) - Upward direction that the rotation tries to get close to. Defaults to `(0.0, 1.0, 0.0)`.

# Output Values
* [output:Rotate] (3D Vector) - Rotation that have the given forward vector.

# Usage
This node returns a rotation given a direction to look at.
The returned rotation's forward vector will have
the same direction as [input:Forward_Vector] (up to scaling the vector).
Direction vector can determine the rotation's pitch and yaw, but not roll.
Thus, an extra parameter, [input:Upward_Vector], is passed in to determine the roll.
A roll is chosen so that the upward vector of the rotation will be
as close to [input:Upward_Vector] as possible.
The default value of the [input:Upward_Vector], `(0.0, 1.0, 0.0)`,
is suitable for most purposes.

This node is often used to get an entity to look toward a certain direction.
See example below.

# Example
In this example, when tab is selected,
the entity will start turning toward the character that selected the tab for 2 seconds,
ending up facing the character when it stops.
Note that [node:activate_basic_motion_device] was not needed to start moving.
[image:add_target_oriented_rotation_based_motion_device_example]

# Notes
* If [input:Forward_Vector] is the zero vector, `(0.0, 0.0, 0.0)`,
  this node returns the zero vector.
* If [input:Upward_Vector] is the zero vector, `(0.0, 0.0, 0.0)`,
  the behavior of this node was difficult to comprehend.
  We recommend that [input:Upward_Vector] is not set to the zero vector.
* This function is discontinuous
  where [input:Forward_Vector] is parallel to [input:Upward_Vector],
  as the upward vector can no longer specify the roll preference in this case.
  When [input:Forward_Vector] and [input:Upward_Vector] are both `(0.0, 1.0, 0.0)`,
  this node returns `(270.0, 0.0, 0.0)`.    

# Performance
This node took ~2 units to run on average.

# See Also
* [node:3d_vector_rotation]

# Authors
* kokokokomi222
