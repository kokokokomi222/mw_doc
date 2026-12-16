# Summary

[beyond_mode_only]

Gets entities that have a specific entity in their aggro list.

# Input Parameters
* [input:Query_Target] (Entity) - Entity to query.

# Output Values
* [output:Aggro_Owner_List] (Entity List) - List of aggro owners that has the queried entity in the aggro list.

# Usage
This node is only meaningful in custom aggro mode,
which can be configured from stage setting.
Custom aggro lets you control targeting behavior for creatures and objects.
In default aggro mode, none of the custom aggro nodes work.
[image:custom_aggro_config]
See [hoyo:mhw9ut96q96y:aggro configuration]
for more detail and vocabulary on custom aggro mode.

Use this node to get all aggro owners that have a specific entity in their aggro list.

# Example
In this example, we have a skill that signals the server node graph with the character entity.
We iterate over all entity that have the character in their aggro list,
and then remove the character from those aggro lists.
[image:remove_target_entity_from_aggro_list_example]

# Notes
* If the stage is in default aggro mode, this node returns the empty list.
* If [input:Target_Entity] is not a character, creature, or object entity,
  this node raises "Entity does not exist" error,
  which can be misleading, and returns the empty list.

# Performance
The performance of this node appears to depend on the number of aggro owners on the field.
This node took ~6 units to run on average on a stage with 20 aggro owners.

# See Also
* [node:get_list_of_owners_that_have_the_target_as_their_aggro_target]
* [node:get_the_aggro_list_of_the_specified_entity]
* [node:query_the_aggro_value_of_the_specified_entity]

# Authors
* kokokokomi222
