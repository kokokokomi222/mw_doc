# Summary

[beyond_mode_only]

Gets aggro generation multiplier of an entity.

# Input Parameters
* [input:Query_Target] (Entity) - Entity to get the aggro generation multiplier for.

# Output Values
* [output:Aggro_Multiplier] (Float) - Aggro generation multiplier of the entity.

# Usage
This node only works in custom aggro mode,
which can be configured from stage setting.
Custom aggro lets you control targeting behavior for creatures and objects.
In default aggro mode, none of the custom aggro nodes work.
[image:custom_aggro_config]
See [hoyo:mhw9ut96q96y:aggro configuration]
for more detail and vocabulary on custom aggro mode.

Aggro generation multiplier is the value multiplied
to the damage dealt to compute the aggro gained by the entity.
For example, say a character has the aggro generation multiplier of 3.0.
If the character deals 100 damage to a slime,
the slime adds 300 aggro value for the character.
Aggro generation multiplier can be configured in Aggro Configuration component.
[image:aggro_generation_multiplier_config]
For characters, the component is available in their class.
[image:aggro_generation_multiplier_config_character]

# Example
**TO BE ADDED**

# Notes
* If the stage is in default aggro mode, this node returns `0`.
* If [input:Query_Target] is not a character, creature, or object entity,
  this node raises "Entity does not exist" error,
  which can be misleading, and returns `0`.

# Performance
This node took ~2 units to run on average.

# See Also
* [node:query_the_aggro_value_of_the_specified_entity]

# Authors
* kokokokomi222
