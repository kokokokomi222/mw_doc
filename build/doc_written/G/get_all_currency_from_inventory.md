# Summary
Gets all currencies in an inventory.

# Input Parameters
* [input:Inventory_Owner_Entity] (Entity) - Entity with an inventory component.

# Output Values
* [output:Currency_Dictionary] (Dictionary) - Dictionary of currencies in the inventory. Keys are configuration IDs of the currencies and values are the number of the currencies.

# Usage
Entities in Miliastra can have an inventory component that can hold items.
The inventory component can additionally hold currencies.
Players can interact with their character's inventory
and see the amounts of currencies they are holding
by opening the inventory menu in the game.
[image:currency_demo]

Use this node to get all currencies in an inventory.
Consider using [node:get_inventory_currency_quantity] instead
if you just need the amount of a specific currency.

# Example
In this example, we get the number of different currencies
that is in the inventory of the character that selected the tab.
[image:get_all_inventory_currency_example]

# Notes
* If [input:Inventory_Owner_Entity] does not exist,
  this node raises "Entity does not exist" error and returns the empty dictionary.
* If [input:Inventory_Owner_Entity] does not have an inventory component,
  this node raises "Entity component does not exist" error and returns the empty dictionary.

# Performance
This node took ~15 units to run on average
when there are 5 different currencies in the inventory.

# See Also
* [node:get_inventory_currency_quantity]
* [node:get_all_basic_items_from_inventory]
* [node:get_inventory_capacity]
* [node:increase_inventory_currency_quantity]
* [node:when_the_quantity_of_inventory_currency_changes]

# Authors
* kokokokomi222
