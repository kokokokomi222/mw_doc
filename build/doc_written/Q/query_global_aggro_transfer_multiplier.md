# Summary

[beyond_mode_only]

Gets the global aggro transfer multiplier.

# Output Values
* [output:Global_Aggro_Transfer_Multiplier] (Floating Point Numbers) - The global aggro transfer multiplier, as configured in the stage setting. Default is `1.2`.

# Usage
This node only works in custom aggro mode,
which can be configured from stage setting.
Custom aggro lets you control targeting behavior for creatures and objects.
In default aggro mode, none of the custom aggro nodes work.
[image:custom_aggro_config]
See [hoyo:mhw9ut96q96y:aggro configuration]
for more detail and vocabulary on custom aggro mode.

# Example
In this example, we have a tab on an aggro owner.
When the tab is selected, we get the aggro value of the aggro target of the aggro owner.
We multiply that value with the global aggro transfer multiplier and print the result.
The resulting number is the amount of aggro value needed for this aggro owner to change target.
[image:query_the_aggro_value_of_the_specified_entity_example]

# Notes
* If the stage is in default aggro mode, this node returns `0`.
* The global aggro transfer multiplier is clamped to `1.01` and `99999.0`.
  Default value is `1.2`.
  Lower value means aggro owner will change target more frequently.

# Performance
This node took ~2 units to run on average.

# See Also
* **TO BE ADDED**

# Authors
* kokokokomi222
