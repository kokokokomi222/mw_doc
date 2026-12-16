# Summary

[beyond_mode_only]

Gets the aggro list of an entity.

# Input Parameters
* [input:Target_Entity] (Entity) - Entity to get the aggro list from.

# Output Values
* [output:Aggro_List] (Entity List) - Aggro list of the target entity.

# Usage
This node only works in custom aggro mode,
which can be configured from stage setting.
Custom aggro lets you control targeting behavior for creatures and objects.
In default aggro mode, none of the custom aggro nodes work.
[image:custom_aggro_config]
See [hoyo:mhw9ut96q96y:aggro configuration]
for more detail and vocabulary on custom aggro mode.

Use this node to get the aggro list of an entity.

# Example
In this example, when the entity that mounts this node graph is attacked,
we check whether it has three or more entities in the entity's aggro list.
If it does, we clear the aggro list of that entity.
[image:clear_specified_targets_aggro_list_example]

# Notes
* If the stage is in default aggro mode,
  this node raises "Entity component does not exist" error,
  and returns the empty list.
* If [input:Target_Entity] is not a character, creature, or object entity,
  this node raises "Entity does not exist" error,
  which can be misleading, and returns the empty list.
* If [input:Target_Entity] is not an aggro owner,
  (such as object entity with aggro record disabled or character entity),
  this node raises "Entity component does not exist" error,
  and returns the empty list.
* [output:Aggro_List] appears to be sorted by the aggro value in descending order,
  but this requires more testing.

# Performance
This node took ~8 units to run on average when the aggro list had length at most 5.

# See Also
* [node:get_the_aggro_target_of_the_specified_entity]
* [node:get_list_of_owners_who_have_the_target_in_their_aggro_list]

# Authors
* kokokokomi222