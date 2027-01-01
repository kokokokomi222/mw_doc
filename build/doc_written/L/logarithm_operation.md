# Summary
Calculates the logarithm.

# Input Parameters
* [input:Real_Number] (Floating Point Numbers) - Value to compute logarithm with. Must be positive.
* [input:Base] (Floating Point Numbers) - Base of the logarithm. Must be positive and not equal to 1.

# Output Values
* [output:Result] (Floating Point Numbers) - The logarithm of the input value with the given base.

# Usage
Logarithm is the inverse of [node:exponentiation]:
the output is the exponent that would yield the input value
when the base is raised to the power of the exponent.

# Example
In this example, we want to get the number of digits of a positive integer.
First we convert the number to float,
then we evaluate the logarithm of that number in base 10.
After the number is rounded down and add 1,
we get the number of digits of the input number.
[image:logarithm_operation_example]

# Notes
* If [input:Real_Number] is not positive or [input:Base] is not positive,
  this node raises "Logarithm input parameter is less than or equal to 0" error
  and returns `0.0`.
* If [input:Base] is `1.0`,
  this node raises "Logarithm base is 1" error
  and returns `3.40282e+38`, the largest 32-bit floating point number.
* The base of the natural logarithm is e, which is approximately `2.71828`.
  Miliastra does not provide this constant from a node.

# Performance
This node took ~2 units to run on average.

# See Also
* [node:exponentiation]

# Authors
* kokokokomi222
