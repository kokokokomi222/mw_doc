# Summary
Returns the smaller of two inputs.

# Input Parameters
* [input:Input_1] (Generic) - First input value. Must be an integer or a floating point number.
* [input:Input_2] (Generic) - Second input value. Must be an integer or a floating point number.

# Output Values
* [output:Smaller_Value] (Generic) - Smaller input value.

# Usage
Use this node to get the smaller of two values.
Use [node:get_minimum_value_from_list] instead
if you want to get the maximum value from a list.

# Example
In this example, we raise the player's current class level by 10
when the player selects the tab.
Before we set the class level, we take the smaller value of
the new computed level and 90.
Thus, the player's level will be capped at 90 by this node graph.
[image:take_smaller_value_example]

# Notes
* Changing the type of [input:Input_1], [input:Input_2], or [output:Smaller_Value]
  will change the type of the others to match it.

# Performance
This node took ~2 units to run on average.

# See Also
* [node:take_larger_value]
* [node:range_limiting_operation]
* [node:get_minimum_value_from_list]

# Authors
* kokokokomi222
