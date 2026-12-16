# Summary
Calculates arcsine.

# Input Parameters
* [input:Input] (Floating Point Numbers) - Value between -1 and 1.

# Output Values
* [output:Radian] (Floating Point Numbers) - Arcsine of the input in radians. Ranges from -π/2 to π/2.

# Usage
Use this node to compute arcsine (inverse of [node:sine_function]) of a value,
outputting the result in the unit of radian.
If you want the output in degrees, use [node:radians_to_degrees].

# Example
**TO BE ADDED**

# Notes
* If [input:Radian] is less than -1 or greater than 1,
  this node raises "Arcsin input parameter out of range (expected range: \[-1, 1\])"
  and returns `0`.

# Performance
This node took ~1 unit to run on average.

# See Also
* [node:cosine_function]
* [node:sine_function]
* [node:tangent_function]
* [node:arccosine_function]
* [node:arctangent_function]
* [node:degrees_to_radians]
* [node:radians_to_degrees]

# Authors
* kokokokomi222
