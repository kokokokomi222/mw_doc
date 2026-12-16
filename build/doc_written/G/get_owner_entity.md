# Summary
Gets the owner of an entity.

# Input Parameters
* [input:Target_Entity] (Entity) - Entity to get the owner for.

# Output Values
* [output:Owner_Entity] (Entity) - Owner of the entity.

# Usage
Dynamically created entity (from [node:create_prefab] or [node:create_prefab_group])
can have its owner set at its creation.
This node returns that owner of the entity.

To get the list of entities owned instead,
use [node:get_list_of_entities_owned_by_the_entity].

# Example
In this example, we create an instance of a prefab when the tab is selected.
We set the owner of the created instance as the character that selected the tab.
We check whether the created entity has the right owner as expected.
If true, we print "Assertion passed!".
[image:get_owner_entity_example]

# Notes
* If [input:Target_Entity] does not exist,
  this node raises "Entity does not exist" error
  and returns the default entity `0`.
* If [input:Target_Entity] does not have an owner,
  this node returns the default entity `0`.

# Performance
This node took ~1 unit to run on average.

# See Also
* [node:get_list_of_entities_owned_by_the_entity]

# Authors
* kokokokomi222