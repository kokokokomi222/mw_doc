# Summary
Gets the number of an item in an inventory.

# Input Parameters
* [input:Inventory_Owner_Entity] (Entity) - Entity with an inventory component.
* [input:Item_Config_ID] (Config ID) - Configuration ID of the item to query. e.g. `1107296257`

# Output Values
* [output:Item_Quantity] (Integer) - Number of the item in the inventory.

# Usage
Entities in Miliastra can have an inventory component that can hold items.
Players can interact with their character's inventory
by opening the inventory menu in the game.
[image:inventory_demo]

Use this node to get the number of an item in an inventory.
Consider using [node:get_all_basic_items_from_inventory] instead
if you need the count of all items in the inventory.

# Example
In this example, we are printing how many items (with configuration ID `1107296257`)
are in the inventory of the character that selects the tab.
[image:get_inventory_item_quantity_example]

# Notes
* If [input:Inventory_Owner_Entity] does not exist,
  this node raises "Entity does not exist" error and returns `0`.
* If [input:Inventory_Owner_Entity] does not have an inventory component,
  this node raises "Entity component does not exist" error and returns `0`.
* If [input:Item_Config_ID] is not a configuration ID of an item,
  this node returns `0`.
* If there are multiple stacks of one item in the inventory,
  this node returns the total amount of the item in the stacks.

# Performance
This node took ~3 units to run on average.

# See Also
* [node:get_all_basic_items_from_inventory]
* [node:get_inventory_capacity]
* [node:increase_inventory_item_quantity]
* [node:when_item_is_added_to_inventory]
* [node:when_item_is_lost_from_inventory]
* [node:when_the_quantity_of_inventory_item_changes]

# Authors
* kokokokomi222
