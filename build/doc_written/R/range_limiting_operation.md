# Summary
Clamps a value to a range.

# Input Parameters
* [input:Input] (Generic) - Value to clamp. Must be integer or floating point number.
* [input:Lower_Limit] (Generic) - Lower bound for the range. Must be integer or floating point number.
* [input:Upper_Limit] (Generic) - Upper bound for the range. Must be integer or floating point number.

# Output Values
* [output:Result] (Generic) - Input value clamped to the range.

# Usage
Use this node to clamp a value into a range.
If only one of the bound is needed for the range,
use [node:take_larger_value] or [node:take_smaller_value] instead.

# Example
In this example, we have a node graph mounted on the player.
When it receives `Music Volume Change` signal,
where `volume` is a floating point number ranging from `0` to `100`,
it computes the reasonable amplitude scale for the requested volume change
(the formula used here is `100 * 10^((volume-100)*0.015)`)
and use this node to change the music volume for the player.
[image:adjust_player_background_music_volume_example]

# Notes
* Changing the type of [input:Input], [input:Lower_Limit], [input:Upper_Limit], or [output:Result]
  will change the type of the others to match it.
* If [input:Lower_Limit] is greater than [input:Upper_Limit],
  this node raises "Range limit operation: lower bound greater than upper bound"
  and returns `0`.

# Performance
This node took ~2 units to run on average.

# See Also
* [node:take_larger_value]
* [node:take_smaller_value]

# Authors
* kokokokomi222
