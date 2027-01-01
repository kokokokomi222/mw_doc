# Summary
Gets the number of an item in a loot.

# Input Parameters
* [input:Loot_Entity] (Entity) - Entity that is an instance of a loot prefab.
* [input:Item_Config_ID] (Config ID) - Configuration ID of the item to query. e.g. `1107296257`

# Output Values
* [output:Item_Quantity] (Integer) - Number of the item in the loot of the entity.

# Usage
Loot is an entity that holds items.
Characters can pick up the loot and add the items to their inventory.
Entities can be configured to drop a loot on their destruction
using the trophies component.
Loot can also be placed as an entity with a loot component.
[image:loot_config]

Use this node to get the number of an item in a loot component.
Consider using [node:get_all_items_from_loot_component] instead
if you need the count of all items in the loot component.

# Example
In this example, we have a character skill that sends a signal.
When the signal is received,
we double the number of item (with configuration ID `1107296257`)
in loots that are 10 meters within the character that used the skill.
[image:increase_loot_component_item_quantity_example]

# Notes
* If [input:Loot_Entity] does not exist,
  this node raises "Entity does not exist" error and returns `0`.
* If [input:Loot_Entity] does not have an inventory component,
  this node raises "Entity component does not exist" error and returns `0`.
* If [input:Item_Config_ID] is not a configuration ID of an item,
  this node returns `0`.

# Performance
This node took ~3 units to run on average.

# See Also
* [node:get_all_items_from_loot_component]
* [node:increase_loot_component_item_quantity]

# Authors
* kokokokomi222
