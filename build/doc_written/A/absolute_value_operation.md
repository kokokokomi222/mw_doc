# Summary
Calculates the absolute value of a number.

# Input Parameters
* [input:Input] (Generic) - Number to take the absolute value. Must be an integer or a floating point number.

# Output Values
* [output:Result] (Generic) - Absolute value of the number.

# Usage
Use this node to compute the absolute value of a number.
Inputting a non-negative number will return the same value,
while a negative number will return the additive inverse of the input value
(i.e. if `x` is negative, this node returns `-x` when `x` is the input).

# Example
In this example, we want to test whether the character that selected the tab is
within 2 meter by 2 meter box around the entity, without using collision trigger.
We first take the relative position of the character from the entity.
If the x component and the z component of that relative position has absolute value less than 1,
then it means that x and z are between -1 and 1.
Thus, we print `"In the box"` in this case.
[image:absolute_value_operation_example]

# Notes
* Changing the type of [input:Input] or [output:Result]
  will change the type of the others to match it.

# Performance
This node took ~1 unit to run on average (for either integer or float).

# See Also
* [node:sign_operation]

# Authors
* kokokokomi222
