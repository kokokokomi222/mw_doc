# Summary
Gets the amount of a currency in an inventory.

# Input Parameters
* [input:Inventory_Owner_Entity] (Entity) - Entity with an inventory component.
* [input:Currency_Config_ID] (Config ID) - Configuration ID of the currency to query, as configured in Currency and Inventory. e.g. `1115684865`

# Output Values
* [output:Resource_Quantity] (Integer) - Amount of the currency in the inventory.

# Usage
Entities in Miliastra can have an inventory component that can hold items.
The inventory component can additionally hold currencies.
Players can interact with their character's inventory
and see the amounts of currencies they are holding
by opening the inventory menu in the game.
[image:currency_demo]

Use this node to get the amount of a currency in an inventory.
Consider using [node:get_all_basic_items_from_inventory] instead
if you need the amount of all currencies in the inventory.

# Example
In this example, we are printing how much currency (with configuration ID `1115684865`)
is in the inventory of the character that selects the tab.
[image:get_inventory_currency_quantity_example]

# Notes
* If [input:Inventory_Owner_Entity] does not exist,
  this node raises "Entity does not exist" error and returns `0`.
* If [input:Inventory_Owner_Entity] does not have an inventory component,
  this node raises "Entity component does not exist" error and returns `0`.
* If [input:Currency_Config_ID] is not a configuration ID of a currency,
  this node returns `0`.

# Performance
This node took ~3 units to run on average.

# See Also
* [node:get_all_currency_from_inventory]
* [node:increase_inventory_currency_quantity]
* [node:when_the_quantity_of_inventory_currency_changes]

# Authors
* kokokokomi222
