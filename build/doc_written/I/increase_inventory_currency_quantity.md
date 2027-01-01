# Summary
Changes the amount of a currency in an inventory.

# Input Parameters
* [input:Inventory_Owner_Entity] (Entity) - Entity with an inventory component.
* [input:Currency_Config_ID] (Config ID) - Configuration ID of the currency to change, as configured in Currency and Inventory. e.g. `1115684865`
* [input:Increase_Value] (Integer) - The value to add to the amount of the currency. Positive value will increase the amount of the currency. Negative value will decrease the amount of the currency.

# Usage
Entities in Miliastra can have an inventory component that can hold items.
The inventory component can additionally hold currencies.
Players can interact with their character's inventory
and see the amounts of currencies they are holding
by opening the inventory menu in the game.
[image:currency_demo]

Use this node to change the amount of a currency in an inventory.

# Example
In this example, we give 100 currency (with configuration ID `1115684865`)
to the character that selects the tab.
[image:increase_inventory_currency_quantity_example]

# Notes
* If [input:Inventory_Owner_Entity] does not exist,
  this node raises "Entity does not exist" error.
* If [input:Inventory_Owner_Entity] does not have an inventory component,
  this node raises "Entity component does not exist" error.
* If [input:Currency_Config_ID] is not a configuration ID of a currency,
  this node raises "Configuration ID does not exist" error.
* If [input:Increase_Value] is `0`,
  this node does not trigger [node:when_the_quantity_of_inventory_currency_changes].
* If [input:Increase_Value] would change the amount of the currency to negative,
  the amount of the currency in the inventory is set to 0.
  For example, if there are 100 coins in an inventory,
  and we attempt to remove 120 coins using this node,
  there will be 0 coins left in the inventory
  and trigger [node:when_the_quantity_of_inventory_currency_changes]
  with the currency change value as `-100`.
* If [input:Increase_Value] would change the amount of the currency
  to be greater than or equal to 10000000 (ten million), this node is no-op.
  In particular, this node does not set the amount of the currency
  to the maximum value, 9999999.

# Performance
This node took ~10 units to run on average.

# See Also
* [node:get_inventory_currency_quantity]
* [node:get_all_currency_from_inventory]
* [node:when_the_quantity_of_inventory_currency_changes]
* [node:increase_inventory_item_quantity]

# Authors
* kokokokomi222
