# Summary

[beyond_mode_only]

Gets the aggro value.

# Input Parameters
* [input:Query_Target] (Entity) - Entity to query the aggro value for.
* [input:Aggro_Owner] (Entity) -  Aggro owner entity.

# Output Values
* [output:Aggro_Value] (Integer) - Aggro value of the query target on the aggro owner's aggro list.

# Usage
This node only works in custom aggro mode,
which can be configured from stage setting.
Custom aggro lets you control targeting behavior for creatures and objects.
In default aggro mode, none of the custom aggro nodes work.
[image:custom_aggro_config]
See [hoyo:mhw9ut96q96y:aggro configuration]
for more detail and vocabulary on custom aggro mode.

Use this node to get the aggro value.

# Example
In this example, we increase the aggro value of the character that selected the tab by `1000`
for the aggro owner entity which has this node graph mounted.
[image:set_the_aggro_value_of_the_specified_entity_example]

# Notes
* If the stage is in default aggro mode,
  this node raises "Entity component does not exist" error,
  and returns `0`.
* If [input:Query_Target] is not a character, creature, or object entity,
  this node raises "Entity does not exist" error, which can be misleading,
  and returns `0`.
* If [input:Aggro_Owner] is not a character, creature, or object entity,
  this node raises "Entity does not exist" error, which can be misleading,
  and returns `0`.
* If [input:Aggro_Owner] is not an aggro owner
  (such as object entity with aggro record disabled or character entity),
  this node raises "Entity component does not exist" error,
  and returns `0`.
* If [input:Query_Target] is not in the aggro list of [input:Aggro_Owner],
  this node returns `0`.

# Performance
This node took ~2 units to run on average.

# See Also
* [node:set_the_aggro_value_of_specified_entity]

# Authors
* kokokokomi222
