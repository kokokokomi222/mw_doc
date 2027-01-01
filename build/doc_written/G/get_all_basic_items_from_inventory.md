# Summary
Gets all items in an inventory.

# Input Parameters
* [input:Inventory_Owner_Entity] (Entity) - Entity with an inventory component.

# Output Values
* [output:Basic_Item_Dictionary] (Dictionary) - Dictionary of items in the inventory. Keys are configuration IDs of the items and values are the number of items.

# Usage
Entities in Miliastra can have an inventory component that can hold items.
Players can interact with their character's inventory
by opening the inventory menu in the game.
[image:inventory_demo]

Use this node to get all items in an inventory.
Items returned by this node include both normal items and equipments.
Consider using [node:get_inventory_item_quantity] instead
if you just need the count of a specific item.

# Example
In this example, we have an entity node graph mounted on a chest.
We check whether two particular items
exist in the inventory of the character that selected the tab.
If an item with configuration ID `1107296259` and
an item with configuration ID `1107296260` are in the character's inventory,
we set the preset status to open the chest.
Otherwise, we show a text bubble saying that the chest cannot open.
[image:get_all_inventory_basic_items_example]

# Notes
* This node was renamed from "Get all basic items from Inventory" to "Get All Inventory Basic Items".
* If [input:Inventory_Owner_Entity] does not exist,
  this node raises "Entity does not exist" error and returns the empty dictionary.
* If [input:Inventory_Owner_Entity] does not have an inventory component,
  this node raises "Entity component does not exist" error and returns the empty dictionary.
* If there are multiple stacks of one item in the inventory,
  this node returns the total amount of the item in the stacks.

# Performance
The performance of this node depends on the number of items in the inventory.
This is maybe because the debugger stores and/or serializes the dictionary,
but we are unsure how much faster it runs in release.

This node took ~30 units to run on average
when there are 10 different items in the inventory.

# See Also
* [node:get_inventory_item_quantity]
* [node:get_all_currency_from_inventory]
* [node:get_all_equipment_from_inventory]
* [node:get_inventory_capacity]
* [node:increase_inventory_item_quantity]
* [node:when_item_is_added_to_inventory]
* [node:when_item_is_lost_from_inventory]
* [node:when_the_quantity_of_inventory_item_changes]

# Authors
* kokokokomi222
