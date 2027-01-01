# Summary
Computes the modulo operation.

# Input Parameters
* [input:A] (Integer) - First operand for modulo operation.
* [input:B] (Integer) - Second operand for modulo operation.

# Output Values
* [output:Result] (Integer) - A modulo B.

# Usage
Modulo operation gives the remainder from an integer division.
Given integer inputs A and B such that B is not 0,
we have `A = x * B + y`
where x is the result of [node:division]
and y is the result of this node.

Integer division is performed so that the result is rounded toward 0.
For example:

* `27 / 10` results in the remainder of `7` (27 = 2 \* 10 + 7).
* `27 / -10` results in the remainder of `7` (27 = -2 \* -10 + 7).
* `-27 / 10` results in the remainder of `-7` (-27 = -2 \* 10 + -7).
* `-27 / -10` results in the remainder of `-7` (-27 = 2 \* -10 + -7).

# Example
In this example, we want to cycle through different text bubbles in a loop.
We first make a looping timer on the entity when it is created.
When the timer is triggered,
we subtract 1 from the number of loops,
take modulo of the value by 3,
then use the value as index into a list of configuration ID for the text bubble.
[image:modulo_operation_example]

# Notes
* If [input:B] is `0`,
  this node raises "Modulo operand is 0" error and returns `0`.
* If [input:A] is positive, [output:Result] will return a non-negative value.
  [output:Result] will range from `0` to `abs(B)-1`, inclusive of both ends,
  where `abs(B)` is the absolute value of B.
  For example, if A is 10 and B is -3, the result is 1.
* If [input:A] is negative, [output:Result] will return a non-positive value.
  [output:Result] will range from `-abs(B)+1` to `0`, inclusive of both ends,
  where `abs(B)` is the absolute value of B.
  For example, if A is -10 and B is 3, the result is -1.

# Performance
This node took ~2 units to run on average.

# See Also
* [node:division]

# Authors
* kokokokomi222
