# Summary
Calculates a number raised to the power of another number.

# Input Parameters
* [input:Base] (Generic) - Base of the exponentiation. Must be integer or floating point number.
* [input:Exponent] (Generic) - Exponent of the exponentiation. Must be integer or floating point number.

# Output Values
* [output:Result] (Generic) - Result of the base raised to the power of the exponent.

# Usage
Exponentiation could be defined as a repeated multiplication of base by exponent,
but the definition can be naturally extended to real numbers.
It may be useful for multiplicatively scaling values for players.

# Example
In this example, we have a node graph mounted on the player.
When it receives `Music Volume Change` signal,
where `volume` is a floating point number ranging from `0` to `100`,
it computes the reasonable amplitude scale for the requested volume change
(the formula used here is `100 * 10^((volume-100)*0.015)`)
and use this node to change the music volume for the player.
[image:adjust_player_background_music_volume_example]

# Notes
* If the type of the inputs is integer and [input:Exponent] is negative,
  this node returns `0`.
* If the type of the inputs is integer and [input:Base] and [input:Exponent] are both `0`,
  this node returns `1`, which is the correct value for most purposes.
* If the type of the inputs is integer
  and the result overflows or underflows the 32-bit signed integer
  (i.e. smaller than -2,147,483,648 or greater than 2,147,483,647),
  this node returns `-2147483648`, the smallest 32-bit signed integer.
* If the type of the inputs is floating point number,
  [input:Base] is negative,
  and [input:Exponent] is not an integer,
  this node returns `NaN` (not a number).
* If the type of the inputs is floating point number and [input:Base] and [input:Exponent] are both `0`,
  this node returns `1`, which is the correct value for most purposes.
* If the type of the inputs is floating point number
  and the result overflows the 32-bit floating point number,
  (i.e. greater than `~3.4028234664 * 10^38`),
  this node returns `3.40282e+38`, the largest 32-bit floating point number.
* If the type of the inputs is floating point number
  and the result underflows the 32-bit floating point number,
  (i.e. less than `~-3.4028234664 * 10^38`),
  this node returns `-3.40282e+38`, the smallest 32-bit floating point number.
* The base of the natural exponentiation is e, which is approximately `2.71828`.
  Miliastra does not provide this constant from a node.

# Performance
This node took ~2 units to run on average.

# See Also
* [node:logarithm_operation]

# Authors
* kokokokomi222
