# Summary

[beyond_mode_only]

Removes from aggro list.

# Input Parameters
* [input:Target_Entity] (Entity) - Aggro list entry entity to remove.
* [input:Aggro_Owner_Entity] (Entity) - Aggro owner entity to remove from.

# Usage
This node only works in custom aggro mode,
which can be configured from stage setting.
Custom aggro lets you control targeting behavior for creatures and objects.
In default aggro mode, none of the custom aggro nodes work.
[image:custom_aggro_config]
See [hoyo:mhw9ut96q96y:aggro configuration]
for more detail and vocabulary on custom aggro mode.

Use this node to remove an entry from aggro list.

# Example
In this example, we have a skill that signals the server node graph with the character entity.
We iterate over all entity that have the character in their aggro list,
and then remove the character from those aggro lists.
[image:remove_target_entity_from_aggro_list_example]

# Notes
* If the stage is in default aggro mode,
  this node raises "Entity component does not exist" error.
* If [input:Target_Entity] is not a character, creature, or object entity,
  this node raises "Entity does not exist" error, which can be misleading.
* If [input:Aggro_Owner] is not a character, creature, or object entity,
  this node raises "Entity does not exist" error, which can be misleading.
* If [input:Aggro_Owner] is not an aggro owner
  (such as object entity with aggro record disabled or character entity),
  this node raises "Entity component does not exist" error.
* If the resulting aggro list is empty,
  [input:Aggro_Owner_Entity] leaves battle,
  triggering [node:when_self_leaves_combat] and [node:when_aggro_target_changes].

# Performance
This node took ~15 units to run on average
if [input:Target_Entity] is in the aggro list of [input:Aggro_Owner].
This node took ~1 unit to run on average otherwise.

# See Also
* [node:set_the_aggro_value_of_specified_entity]
* [node:clear_specified_targets_aggro_list]
* [node:when_self_leaves_combat]
* [node:get_the_aggro_list_of_the_specified_entity]

# Authors
* kokokokomi222
