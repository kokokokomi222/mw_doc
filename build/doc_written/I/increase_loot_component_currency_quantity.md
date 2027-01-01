# Summary
Changes the amount of a currency in a loot.

# Input Parameters
* [input:Loot_Entity] (Entity) - Entity that is an instance of a loot prefab.
* [input:Currency_Config_ID] (Config ID) - Configuration ID of the currency to change, as configured in Currency and Inventory. e.g. `1115684865`
* [input:Increase_Value] (Integer) - The value to add to the amount of the currency. Positive value will increase the amount of the currency. Negative value will decrease the amount of the currency.

# Usage
Loot is an entity that holds items.
Characters can pick up the loot and add the items to their inventory.
Entities can be configured to drop a loot on their destruction
using the trophies component.
Loot can also be placed as an entity with a loot component.
[image:loot_config]

Use this node to change the amount of a currency in a loot component.

# Example
In this example, we have a character skill that sends a signal.
When the signal is received,
we double the amount of currency (with configuration ID `1115684865`)
in loots that are 10 meters within the character that used the skill.
[image:increase_loot_component_currency_quantity_example]

# Notes
* If [input:Loot_Entity] does not exist,
  this node raises "Entity does not exist" error.
* If [input:Loot_Entity] does not have a loot component,
  this node raises "Entity component does not exist" error.
* If [input:Currency_Config_ID] is not a configuration ID of a currency,
  this node raises "Configuration ID does not exist" error.
* If [input:Increase_Value] would change the amount of the currency to negative,
  the amount of the currency is set to 0.
* If [input:Increase_Value] would change the amount of the currency
  to be greater than 4294967295 (the largest unsigned 32-bit integer),
  the amount of the currency is set to 4294967295.

# Performance
This node took ~3 units to run on average.

# See Also
* [node:get_loot_component_currency_quantity]
* [node:get_all_currency_from_loot_component]
* [node:increase_loot_component_item_quantity]

# Authors
* kokokokomi222
