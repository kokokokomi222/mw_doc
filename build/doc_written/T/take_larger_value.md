# Summary
Returns the larger of two inputs.

# Input Parameters
* [input:Input_1] (Generic) - First input value. Must be an integer or a floating point number.
* [input:Input_2] (Generic) - Second input value. Must be an integer or a floating point number.

# Output Values
* [output:Larger_Value] (Generic) - Larger input value.

# Usage
Use this node to get the larger of two values.
Use [node:get_maximum_value_from_list] instead
if you want to get the maximum value from a list.

# Example
In this example, we reduce the player's current class level by 10
when the player selects the tab.
Before we set the class level, we take the large value of
the new computed level and 20.
Thus, the player's level will not go under 20 by this node graph.
[image:take_larger_value_example]

# Notes
* Changing the type of [input:Input_1], [input:Input_2], or [output:Larger_Value]
  will change the type of the others to match it.

# Performance
This node took ~2 units to run on average.

# See Also
* [node:take_smaller_value]
* [node:range_limiting_operation]
* [node:get_maximum_value_from_list]

# Authors
* kokokokomi222
