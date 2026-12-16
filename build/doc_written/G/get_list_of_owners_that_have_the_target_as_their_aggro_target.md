# Summary

[beyond_mode_only]

Gets entities that are aggro targeting a specific entity.

# Input Parameters
* [input:Target_Entity] (Entity) - Entity to query.

# Output Values
* [output:Aggro_Owner_List] (Entity List) - List of aggro owners that are targeting the queried entity.

# Usage
This node is only meaningful in custom aggro mode,
which can be configured from stage setting.
Custom aggro lets you control targeting behavior for creatures and objects.
In default aggro mode, none of the custom aggro nodes work.
[image:custom_aggro_config]
See [hoyo:mhw9ut96q96y:aggro configuration]
for more detail and vocabulary on custom aggro mode.

Use this node to get all aggro owners that are targeting a specific entity.

# Example
In this example, we have a skill that signals the server node graph with the character entity.
We iterate over all entity that have the character as their aggro target,
and then activate a nameplate on them.
[image:get_list_of_owners_that_have_the_target_as_their_aggro_target_example]

# Notes
* If the stage is in default aggro mode, this node returns the empty list.
* If [input:Target_Entity] is not a character, creature, or object entity,
  this node raises "Entity does not exist" error,
  which can be misleading, and returns the empty list.

# Performance
The performance of this node appears to depend on the number of aggro owners on the field.
This node took ~6 units to run on average on a stage with 20 aggro owners.

# See Also
* [node:get_list_of_owners_who_have_the_target_in_their_aggro_list]
* [node:get_the_aggro_target_of_the_specified_entity]
* [node:when_aggro_target_changes]

# Authors
* kokokokomi222