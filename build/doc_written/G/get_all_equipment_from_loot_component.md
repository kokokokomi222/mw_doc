# Summary
Gets all equipments in a loot component.

# Input Parameters
* [input:Loot_Entity] (Entity) - Entity that is an instance of a loot prefab.

# Output Values
* [output:Equipment_Index_List] (Integer List) - List of equipment ID of all equipments in the loot of the entity. e.g. `[1, 2, 3]`

# Usage
Loot is an entity that holds items.
Characters can pick up the loot and add the items to their inventory.
Entities can be configured to drop a loot on their destruction
using the trophies component.
Loot can also be placed as an entity with a loot component.
[image:loot_config]

Use this node to get all equipments in a loot component.
Even if the equipment in the loot may not have been initialized,
it can still be returned from this node.
The equipment that has not been initialized will initialize
when a character picks up the equipment from the loot.

# Example
In this example, we get a loot entity by its GUID
then iterate over its equipment and check whether it has a particular configuration ID.
If it does, we print `"This loot has a sword!"`.
[image:get_all_equipment_from_loot_component_example]

# Notes
* If [input:Loot_Entity] does not exist,
  this node raises "Entity does not exist" error and returns the empty list.
* If [input:Loot_Entity] does not have a loot component,
  this node raises "Entity component does not exist" error and returns the empty list.

# Performance
This node took ~3 units to run on average.

# See Also
* [node:get_all_items_from_loot_component]

# Authors
* kokokokomi222