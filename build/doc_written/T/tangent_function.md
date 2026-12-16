# Summary
Calculates tangent.

# Input Parameters
* [input:Radian] (Floating Point Numbers) - Angle. Unit is radians.

# Output Values
* [output:Result] (Floating Point Numbers) - Tangent of the angle.

# Usage
Use this node to compute tangent of an angle given in radians.
If you need to compute tangent of an angle given in degrees,
use [node:degrees_to_radians] first.

# Example
In this example, we compute the height gained
when moving on a slope at an upward angle, given horizontal distance.
[image:tangent_function_example]

# Notes
* If [input:Radian] is less than -π/2 or greater than π/2,
  this node raises "Arctan input parameter out of range (expected range: \[-Pi/2,Pi/2\])" (sic).
  However, it returns the correct value for the extended domain of tangent
  (for example, this node correctly returns approximately -1 for 3π/2).
* IEEE 32-bit float number do not evaluate to infinity or -infinity with tangent function.
  So we can assume that this node always returns a valid number.

# Performance
This node took ~1 unit to run on average.

# See Also
* [node:cosine_function]
* [node:sine_function]
* [node:arccosine_function]
* [node:arcsine_function]
* [node:arctangent_function]
* [node:degrees_to_radians]
* [node:radians_to_degrees]

# Authors
* kokokokomi222