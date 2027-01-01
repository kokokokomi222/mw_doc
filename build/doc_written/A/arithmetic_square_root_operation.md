# Summary
Calculates the square root.

# Input Parameters
* [input:Input] (Floating Point Numbers) - Number to take the square root for.

# Output Values
* [output:Result] (Floating Point Numbers) - Square root of the input value.

# Usage
Use this node to compute the square root of a floating point number.

# Example
In this example, we are looking for the smallest square integer, `N^2`,
that is greater or equal to the given number.
We convert the input to float, take the square root,
and round it up to an integer to get the number, `N`.
[image:arithmetic_square_root_operation_example]

# Notes
* If [input:Input] is negative, this node raises
  "Square root input parameter is less than 0" error
  and returns `NaN` (not a number).
* Square root node is strangely missing in the client node graph.
  You may have to estimate using [https://en.wikipedia.org/wiki/Square_root_algorithms#Heron's_method:Heron's method].

# Performance
This node took ~2 units to run on average.

# See Also
* [node:distance_between_two_coordinate_points]

# Authors
* kokokokomi222
