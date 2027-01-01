# Summary
Gets the sign of a value.

# Input Parameters
* [input:Input] (Generic) - Input value. Must be integer or floating point number.

# Output Values
* [output:Result] (Generic) - Sign of the input value. Always `1`, `-1`, or `0`.

# Usage
This node returns `1` if the input is positive,
`-1` if the input is negative,
`0` if the input is 0.

# Example
**TO BE ADDED**

# Notes
* Changing the type of [input:Input] or [output:Result]
  will change the type of the others to match it.
* If [input:Input] is `NaN` (not a number),
  this node returns `0`.

# Performance
This node took ~2 units to run on average.

# See Also
* [node:absolute_value_operation]

# Authors
* kokokokomi222
