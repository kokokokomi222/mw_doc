# Summary
Calculates arccosine.

# Input Parameters
* [input:Input] (Floating Point Numbers) - Value between -1 and 1.

# Output Values
* [output:Radian] (Floating Point Numbers) - Arccosine of the input in radians. Ranges from 0 to π.

# Usage
Use this node to compute arccosine (inverse of [node:cosine_function]) of a value,
outputting the result in the unit of radian.
If you want the output in degrees, use [node:radians_to_degrees].

# Example
**TO BE ADDED**

# Notes
* If [input:Radian] is less than -1 or greater than 1,
  this node raises "Arccos input parameter out of range (expected range: \[-1, 1\])"
  and returns `0`.

# Performance
This node took ~1 unit to run on average.

# See Also
* [node:cosine_function]
* [node:sine_function]
* [node:tangent_function]
* [node:arcsine_function]
* [node:arctangent_function]
* [node:degrees_to_radians]
* [node:radians_to_degrees]

# Authors
* kokokokomi222
