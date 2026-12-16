# Summary
Gets the list of entities owned by an entity.

# Input Parameters
* [input:Target_Entity] (Entity) - Entity to get the list for.

# Output Values
* [output:Entity_List] (Entity List) - List of entities that have the target entity as owner.

# Usage
Dynamically created entity (from [node:create_prefab] or [node:create_prefab_group])
can have its owner set at its creation.
This node returns the list of entities owned by an entity.

To get an owner of an entity instead, use [node:get_owner_entity].

# Example
In this example, we get the number of entities owned by the character that selects the tab.
[image:get_list_of_entities_owned_by_the_entity_example]

# Notes
* If [input:Target_Entity] does not exist,
  this node raises "Entity does not exist" error
  and returns the empty list.

# Performance
This node took ~1 unit to run on average.

# See Also
* [node:get_owner_entity]

# Authors
* kokokokomi222
