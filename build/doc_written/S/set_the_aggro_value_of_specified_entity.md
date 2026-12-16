# Summary

[beyond_mode_only]

Sets aggro value.

# Input Parameters
* [input:Target_Entity] (Entity) - Entity to set the aggro value for.
* [input:Aggro_Owner_Entity] (Entity) - Aggro owner entity.
* [input:Aggro_Value] (Integer) - Aggro value to set.

# Usage
This node only works in custom aggro mode,
which can be configured from stage setting.
Custom aggro lets you control targeting behavior for creatures and objects.
In default aggro mode, none of the custom aggro nodes work.
[image:custom_aggro_config]
See [hoyo:mhw9ut96q96y:aggro configuration]
for more detail and vocabulary on custom aggro mode.

Use this node to set aggro value of a target entity in the aggro owner's aggro list.

# Example
In this example, we increase the aggro value of the character that selected the tab by `1000`
for the aggro owner entity which has this node graph mounted.
[image:set_the_aggro_value_of_the_specified_entity_example]

# Notes
* If the stage is in default aggro mode,
  this node raises "Entity component does not exist" error.
* If [input:Target_Entity] is not a character, creature, or object entity,
  this node raises "Entity does not exist" error, which can be misleading.
* If [input:Aggro_Owner_Entity] is not a character, creature, or object entity,
  this node raises "Entity does not exist" error, which can be misleading.
* If [input:Aggro_Owner_Entity] is not an aggro owner
  (such as object entity with aggro record disabled or character entity),
  this node raises "Entity component does not exist" error.
* If [input:Aggro_Value] is negative,
  this node is no-op.
* If [input:Aggro_Value] is `0`,
  the aggro value is set to `1`.
  Thus, this node cannot be used to remove an entity from an aggro list.
  Use [node:remove_target_entity_from_aggro_list] instead.
* If [input:Aggro_Value] is big enough
  (greater than the current aggro target's aggro value times global aggro transfer multiplier),
  this node can change the aggro target of [input:Aggro_Owner_Entity].
* This node works fine even if
  [input:Target_Entity] is not in [input:Aggro_Owner_Entity]'s aggro list.
  If [input:Aggro_Owner_Entity]'s aggro list was empty,
  [input:Aggro_Owner_Entity] enters combat.

# Performance
This node took ~10 units to run on average
if the [input:Target_Entity] is newly added to the aggro list of [input:Aggro_Owner_Entity].
This node took ~5 units to run on average
if the [input:Target_Entity] is already in the aggro list of [input:Aggro_Owner_Entity].
This node took ~1 unit to run on average otherwise.

# See Also
* [node:taunt_target]
* [node:remove_target_entity_from_aggro_list]
* [node:clear_specified_targets_aggro_list]
* [node:query_the_aggro_value_of_the_specified_entity]

# Authors
* kokokokomi222