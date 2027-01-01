# Summary
Increases the capacity of an inventory.

# Input Parameters
* [input:Inventory_Owner_Entity] (Entity) - Entity with an inventory component.
* [input:Increase_Capacity] (Integer) - The value to add to the capacity of the inventory. This value must be positive.

# Usage
Entities in Miliastra can have an inventory component that can hold items.
Players can interact with their character's inventory
by opening the inventory menu in the game.
[image:inventory_demo]

Use this node to increase the maximum capacity of an inventory.
This node cannot decrease capacity.
As of v7.3, there does not seem to be a way to decrease the inventory capacity.

# Example
In this example, we double the capacity of the inventory
of the character that selects the tab.
[image:increase_maximum_inventory_capacity_example]

# Notes
* If [input:Inventory_Owner_Entity] does not exist,
  this node raises "Entity does not exist" error.
* If [input:Inventory_Owner_Entity] does not have an inventory component,
  this node raises "Entity component does not exist" error.
* If [input:Increase_Capacity] is not positive, this node is no-op.
* If [input:Increase_Capacity] would change the capacity to be greater than 500,
  the capacity of the inventory is set to 500.

# Performance
This node took ~2 units to run on average.

# See Also
* [node:get_inventory_capacity]

# Authors
* kokokokomi222
