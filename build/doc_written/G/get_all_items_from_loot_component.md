# Summary
Gets all items in a loot component.

# Input Parameters
* [input:Dropper_Entity] (Entity) - Entity that is an instance of a loot prefab.

# Output Values
* [output:Item_Dictionary] (Dictionary) - Dictionary of items in the loot of the entity. Keys are configuration IDs of the items and values are the number of items.

# Usage
Loot is an entity that holds items.
Characters can pick up the loot and add the items to their inventory.
Entities can be configured to drop a loot on their destruction
using the trophies component.
Loot can also be placed as an entity with a loot component.
[image:loot_config]

Use this node to get all items in a loot component.
Consider using [node:get_loot_component_item_quantity] instead
if you just need the count of a specific item.

# Example
In this example, we get a loot entity by its GUID
then print the number of an item (with configuration ID `1107296257`) in that loot.
[image:get_all_items_from_loot_component_example]

# Notes
* If [input:Dropper_Entity] does not exist,
  this node raises "Entity does not exist" error and returns the empty dictionary.
* If [input:Dropper_Entity] does not have a loot component,
  this node raises "Entity component does not exist" error and returns the empty dictionary.

# Performance
The performance of this node depends on the number of items in the loot component.
This is maybe because the debugger stores and/or serializes the dictionary,
but we are unsure how much faster it runs in release.

This node took ~30 units to run on average
when there are 10 different items in the loot component.

# See Also
* [node:get_loot_component_item_quantity]
* [node:get_all_currency_from_loot_component]
* [node:get_all_equipment_from_loot_component]
* [node:increase_loot_component_item_quantity]

# Authors
* kokokokomi222
