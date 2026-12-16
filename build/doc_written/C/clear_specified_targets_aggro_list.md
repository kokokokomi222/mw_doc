# Summary

[beyond_mode_only]

Clears aggro list.

# Input Parameters
* [input:Aggro_Owner] (Entity) - Aggro owner entity to clear aggro list for.

# Usage
This node only works in custom aggro mode,
which can be configured from stage setting.
Custom aggro lets you control targeting behavior for creatures and objects.
In default aggro mode, none of the custom aggro nodes work.
[image:custom_aggro_config]
See [hoyo:mhw9ut96q96y:aggro configuration]
for more detail and vocabulary on custom aggro mode.

Use this node to clear an aggro list of an aggro owner entity.

# Example
In this example, when the entity that mounts this node graph is attacked,
we check whether it has three or more entities in the entity's aggro list.
If it does, we clear the aggro list of that entity.
[image:clear_specified_targets_aggro_list_example]

# Notes
* If the stage is in default aggro mode,
  this node raises "Entity component does not exist" error.
* If [input:Aggro_Owner] is not a character, creature, or object entity,
  this node raises "Entity does not exist" error, which can be misleading.
* If [input:Aggro_Owner] is not an aggro owner
  (such as object entity with aggro record disabled or character entity),
  this node raises "Entity component does not exist" error.
* If [input:Aggro_Owner]'s aggro list was not empty,
  this node causes [input:Aggro_Owner] to leave combat,
  triggering [node:when_self_leaves_combat].
  [node:when_aggro_target_changes] may trigger multiple times after this node
  (e.g. if entity A and B are in the aggro list and A was the aggro target,
  aggro target may change from A to B, then B to none)

# Performance
This node took ~9 units to run on average.

# See Also
* [node:set_the_aggro_value_of_specified_entity]
* [node:remove_target_entity_from_aggro_list]
* [node:get_the_aggro_list_of_the_specified_entity]

# Authors
* kokokokomi222