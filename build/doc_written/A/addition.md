# Summary
Adds two numbers.

# Input Parameters
* [input:A] (Generic) - First number to add. Must be an integer or a floating point number.
* [input:B] (Generic) - Second number to add. Must be an integer or a floating point number.

# Output Values
* [output:Result] (Generic) - Result of addition of the two input values.

# Usage
Use this node to add two integers or two floating point number.
If you need to add an integer with a float,
use [node:data_type_conversion] to convert the integer to float.

# Example
**TO BE ADDED**

# Notes
* Changing the type of [input:A], [input:B], or [output:Result]
  will change the type of the others to match it.
* Miliastra uses 32-bit signed integer,
  so it can only represent integers between -2,147,483,648 and 2,147,483,647, inclusive of both ends.
  If the result of the addition is greater than the maximum value representable by 32-bit integer,
  it will overflow and yield unexpected result.
  For example, if [input:A] is `1500000000` and [input:B] is `1500000000`,
  this node outputs `-1294967296`.
  It can also underflow if the result is too small.
* If [input:A] or [input:B] is `NaN` (not a number),
  this node returns `NaN`.
* Miliastra uses 32-bit floating point number,
  so all the usual issues dealing with 32-bit floats are relevant.
  Addition is not associative.
  Repeated arithmetic operations can accumulate precision loss and result in unexpected result.

# Performance
This node took ~2 units to run on average (for either integer or float).

# See Also
* [node:subtraction]

# Authors
* kokokokomi222