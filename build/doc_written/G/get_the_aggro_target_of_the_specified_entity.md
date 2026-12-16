# Summary

[beyond_mode_only]

Gets the aggro target of an entity.

# Input Parameters
* [input:Aggro_Owner] (Entity) - Entity to get the aggro target from.

# Output Values
* [output:Aggro_Target] (Entity) - Aggro target of the entity. Default entity `0` if the entity does not have an aggro target.

# Usage
This node only works in custom aggro mode,
which can be configured from stage setting.
Custom aggro lets you control targeting behavior for creatures and objects.
In default aggro mode, none of the custom aggro nodes work.
[image:custom_aggro_config]
See [hoyo:mhw9ut96q96y:aggro configuration]
for more detail and vocabulary on custom aggro mode.

Use this node to get the aggro target of an entity.

# Example
In this example, we have a tab on an aggro owner.
When the tab is selected, we get the aggro value of the aggro target of the aggro owner.
We multiply that value with the global aggro transfer multiplier and print the result.
The resulting number is the amount of aggro value needed for this aggro owner to change target.
[image:query_the_aggro_value_of_the_specified_entity_example]

# Notes
* If the stage is in default aggro mode,
  this node raises "Entity component does not exist" error,
  and returns the empty list.
* If [input:Aggro_Owner] is not a character, creature, or object entity,
  this node raises "Entity does not exist" error,
  which can be misleading, and returns the default entity, `0`.
* If [input:Aggro_Owner] is not an aggro owner,
  (such as object entity with aggro record disabled or character entity),
  this node raises "Entity component does not exist" error,
  and returns the default entity, `0`.
* If [input:Aggro_Owner] does not have an aggro target,
  this node returns the default entity, `0`.

# Performance
This node took 1 unit to run on average.

# See Also
* [node:get_list_of_owners_that_have_the_target_as_their_aggro_target]
* [node:get_the_aggro_list_of_the_specified_entity]

# Authors
* kokokokomi222
