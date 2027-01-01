# Summary
Gets the capacity of an inventory.

# Input Parameters
* [input:Inventory_Owner_Entity] (Entity) - Entity with an inventory component.

# Output Values
* [output:Inventory_Capacity] (Integer) - Capacity of the inventory.

# Usage
Entities in Miliastra can have an inventory component that can hold items.
Players can interact with their character's inventory
by opening the inventory menu in the game.
[image:inventory_demo]

Use this node to get the capacity of an inventory component.

# Example
In this example, we double the capacity of the inventory
of the character that selects the tab.
[image:increase_maximum_inventory_capacity_example]

# Notes
* If [input:Inventory_Owner_Entity] does not exist,
  this node raises "Entity does not exist" error and returns `0`.
* If [input:Inventory_Owner_Entity] does not have an inventory component,
  this node raises "Entity component does not exist" error and returns `0`.

# Performance
This node took ~1 unit to run on average.

# See Also
* [node:get_all_basic_items_from_inventory]
* [node:get_inventory_item_quantity]

# Authors
* kokokokomi222
