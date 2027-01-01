# Summary
Changes the number of an item in an inventory.

# Input Parameters
* [input:Inventory_Owner_Entity] (Entity) - Entity with an inventory component.
* [input:Item_Config_ID] (Config ID) - Configuration ID of the item to change. e.g. `1107296257`
* [input:Increase_Value] (Integer) - The value to add to the number of the item. Positive value will increase the number of the item. Negative value will decrease the number of the item.

# Usage
Entities in Miliastra can have an inventory component that can hold items.
Players can interact with their character's inventory
by opening the inventory menu in the game.
[image:inventory_demo]

Use this node to change the number of an item in an inventory.

# Example
In this example, we give 5 items (with configuration ID `1107296257`)
to the character that selects the tab.
[image:increase_inventory_item_quantity_example]

# Notes
* If [input:Inventory_Owner_Entity] does not exist,
  this node raises "Entity does not exist" error.
* If [input:Inventory_Owner_Entity] does not have an inventory component,
  this node raises "Entity component does not exist" error.
* If [input:Item_Config_ID] is not a configuration ID of an item,
  this node raises "Configuration ID does not exist" error.
* If [input:Increase_Value] is `0`,
  this node does not trigger [node:when_the_quantity_of_inventory_item_changes].
* If [input:Increase_Value] would change the number of the item to negative,
  the number of the item in the inventory is set to 0.
  For example, if there are 10 apples in an inventory,
  and we attempt to remove 12 apples using this node,
  there will be 0 apples left in the inventory
  and trigger [node:when_item_is_lost_from_inventory]
  with the quantity lost value as `10`.
* If [input:Increase_Value] would change the number of the item
  to exceed the stack limit of the item, it creates new stacks of the item.
  For example, if there are 5 apples in an inventory,
  the stack limit of the apple is 10,
  and we attempt to add 18 apples using this node,
  there will be two stacks of 10 apples and one stack of 3 apples.
* If [input:Increase_Value] would change the number of the item
  to exceed the inventory capacity, this node is no-op.
  In particular, this node does not fill the remaining capacity with the item.

# Performance
This node took ~12 units to run on average.

# See Also
* [node:get_all_basic_items_from_inventory]
* [node:get_all_basic_items_from_inventory]
* [node:get_inventory_capacity]
* [node:when_item_is_added_to_inventory]
* [node:when_item_is_lost_from_inventory]
* [node:when_the_quantity_of_inventory_currency_changes]
* [node:increase_inventory_currency_quantity]

# Authors
* kokokokomi222
